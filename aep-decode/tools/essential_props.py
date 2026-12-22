# /// script
# requires-python = ">=3.10"
# dependencies = ["py-aep==0.20.0"]
# ///
"""Guard, audit, safe-reduce, and RIFX-restore tool for After Effects Essential Properties
(`ADBE Layer Overrides` and Media Replacement `ADBE Layer Source Alternate` / `blsi` chunks).

Why this exists:
  `py_aep` 0.20.0 stores Media Replacement picks in `prop._blsi` (exposed as `prop.alternate_source`,
  while `prop.value` is always `None`), and `CompItem._source_ids_for_linking()` scans only
  `ldta.source_id` (`layer.source`), omitting `blsi`. As a result:
    - bare `project.reduce_project(roots)` deletes every `Media Replacement Comps` wrapper comp
      and its inner footage, leaving dangling non-zero `blsi` item IDs so every instance falls back
      to the precomp's default media;
    - `wrapper_comp.used_in` is always `[]`, so pruning comps with `not comp.used_in` deletes them;
    - `layer.replace_source(flat_footage)` on an overridden precomp layer drops `ADBE Layer Overrides`.

CLI usage:
  uv run essential_props.py audit <file.aep>
  uv run essential_props.py check <before.aep> <after.aep>
  uv run essential_props.py restore <donor_full.aep> <broken_reduced.aep> <out.aep>

Library usage:
  from essential_props import with_alternate_sources, safe_reduce_project
  removed = safe_reduce_project(project, [deliverable_comp])
"""
import os
import struct
import sys
import py_aep
from py_aep.models.items.composition import CompItem

OVERRIDE_GROUPS = ("ADBE Layer Overrides", "ADBE Source Options Group")
CONTAINER_FORMS = {"Egg!", "Fold", "Item", "Sfdr"}


def with_alternate_sources(roots):
    """Expand `roots` transitively with every item referenced by `layer.source`,
    `track_matte_layer.source`, and `ADBE Layer Source Alternate` (`prop.alternate_source`)."""
    keep = {}
    queue = list(roots)
    while queue:
        it = queue.pop()
        if it is None or it.id in keep:
            continue
        keep[it.id] = it
        if isinstance(it, CompItem):
            for lyr in it.layers:
                src = getattr(lyr, "source", None)
                if src is not None and src.id not in keep:
                    queue.append(src)
                tm = getattr(lyr, "track_matte_layer", None)
                if tm is not None:
                    tsrc = getattr(tm, "source", None)
                    if tsrc is not None and tsrc.id not in keep:
                        queue.append(tsrc)
                for pg in getattr(lyr, "properties", []) or []:
                    if pg.match_name in OVERRIDE_GROUPS:
                        for p in getattr(pg, "properties", []) or []:
                            alt = getattr(p, "alternate_source", None)
                            if alt is not None and alt.id not in keep:
                                queue.append(alt)
    return list(keep.values())


def safe_reduce_project(project, items_to_keep):
    """Drop-in replacement for `project.reduce_project(items_to_keep)` that preserves
    Essential Property `Media Replacement Comps` wrapper comps and their footage."""
    return project.reduce_project(with_alternate_sources(items_to_keep))


def alternate_source_wrapper_ids(project):
    """Return the set of item IDs referenced by any non-zero `blsi` slot in `project`.
    Never delete these comps even though `comp.used_in` reports `[]` in `py_aep` 0.20.0."""
    ids = set()
    for comp in project.compositions:
        for lyr in comp.layers:
            for pg in getattr(lyr, "properties", []) or []:
                if pg.match_name in OVERRIDE_GROUPS:
                    for p in getattr(pg, "properties", []) or []:
                        bv = getattr(getattr(p, "_blsi", None), "value", 0) or 0
                        if bv != 0:
                            ids.add(bv)
    return ids


def snapshot_overrides(aep_path):
    """Return `(items_by_id, slots)` where `slots` maps
    `(comp_id, comp_name, layer_index, layer_name, prop_index, prop_name)` to a signature dict."""
    proj = py_aep.parse(aep_path).project
    items = {it.id: it for it in proj.items.values()}
    slots = {}
    for comp in proj.compositions:
        for li, lyr in enumerate(comp.layers, 1):
            lid = getattr(lyr, "id", None) or li
            for pg in getattr(lyr, "properties", []) or []:
                if pg.match_name != "ADBE Layer Overrides":
                    continue
                for pi, sp in enumerate(getattr(pg, "properties", []) or [], 1):
                    key = (comp.id, comp.name, lid, lyr.name, pi, sp.name)
                    if sp.match_name == "ADBE Layer Source Alternate":
                        bv = getattr(getattr(sp, "_blsi", None), "value", 0) or 0
                        alt = getattr(sp, "alternate_source", None)
                        slots[key] = {
                            "kind": "media",
                            "blsi": bv,
                            "resolved": alt is not None,
                            "target_name": alt.name if alt is not None else None,
                        }
                    else:
                        v = getattr(sp, "value", None)
                        if hasattr(v, "text"):
                            val_repr = ("text", v.text)
                        elif isinstance(v, (list, tuple)):
                            val_repr = tuple(round(x, 4) if isinstance(x, float) else x for x in v)
                        elif isinstance(v, float):
                            val_repr = round(v, 4)
                        else:
                            val_repr = v
                        kfs = getattr(sp, "keyframes", []) or []
                        slots[key] = {
                            "kind": sp.match_name,
                            "value": val_repr,
                            "num_keys": len(kfs),
                            "expr": getattr(sp, "expression", "") or "",
                        }
    return items, slots


def cmd_audit(aep_path):
    items, slots = snapshot_overrides(aep_path)
    media_slots = [s for s in slots.values() if s["kind"] == "media" and s["blsi"] != 0]
    dangling = [(k, s) for k, s in slots.items() if s["kind"] == "media" and s["blsi"] != 0 and not s["resolved"]]
    print(f"{aep_path}: override_props={len(slots)}, active_media_replacements={len(media_slots)}, dangling_blsi={len(dangling)}")
    for (cid, cname, li, lname, _, pname), s in dangling[:25]:
        print(f"  DANGLING [{cid}:{cname}] L#{li} {lname!r} -> {pname!r}: missing item id={s['blsi']}")
    if len(dangling) > 25:
        print(f"  ... ({len(dangling) - 25} more)")
    return 1 if dangling else 0


def cmd_check(before_path, after_path):
    _, slots_a = snapshot_overrides(before_path)
    _, slots_b = snapshot_overrides(after_path)
    errors = []
    for k, sa in sorted(slots_a.items()):
        sb = slots_b.get(k)
        if sb is None:
            errors.append(f"DROPPED OVERRIDE {k}: was {sa}")
            continue
        if sa["kind"] == "media":
            if sa["blsi"] != 0 and sa["resolved"] and not sb["resolved"]:
                errors.append(f"BROKEN MEDIA SLOT {k}: blsi={sa['blsi']} ({sa['target_name']!r}) is now unresolved ({sb})")
            elif sa["target_name"] != sb["target_name"] and sa["resolved"]:
                errors.append(f"CHANGED MEDIA SLOT {k}: {sa['target_name']!r} -> {sb['target_name']!r}")
        elif sa != sb:
            errors.append(f"CHANGED OVERRIDE {k}: {sa} -> {sb}")
    if errors:
        print(f"FAIL: {len(errors)} Essential Property regression(s) between {before_path} and {after_path}:")
        for e in errors[:40]:
            print(" ", e)
        if len(errors) > 40:
            print(f"  ... ({len(errors) - 40} more)")
        return 1
    print(f"OK: all {len(slots_a)} Essential Property overrides in {before_path} preserved in {after_path}.")
    return 0


# ---- Lossless RIFX transplant for restoring stripped Media Replacement Comps ----

def _parse_rifx_containers(data, start=0, end=None):
    if end is None:
        end = len(data)
    pos = start
    nodes = []
    while pos + 8 <= end:
        tag = data[pos : pos + 4].decode("latin1")
        size = struct.unpack(">I", data[pos + 4 : pos + 8])[0]
        bs = pos + 8
        be = min(bs + size, end)
        raw_chunk = data[pos : be + (size & 1)]
        if tag in ("RIFX", "LIST") and bs + 4 <= be:
            form = data[bs : bs + 4].decode("latin1")
            if form in CONTAINER_FORMS:
                children = _parse_rifx_containers(data, bs + 4, be)
                nodes.append([tag, form, size, raw_chunk, children, False])
                pos = be + (size & 1)
                continue
        nodes.append([tag, None, size, raw_chunk, None, False])
        pos = be + (size & 1)
    return nodes


def _pack_node(node):
    tag, form, _, raw_chunk, children, dirty = node
    if children is None or not dirty:
        return raw_chunk
    body = form.encode("latin1") + b"".join(_pack_node(ch) for ch in children)
    pad = b"\x00" if (len(body) & 1) else b""
    return tag.encode("latin1") + struct.pack(">I", len(body)) + body + pad


def _item_id_of(item_node):
    for ct, _, cs, crc, _, _ in item_node[4]:
        if ct == "idta" and cs >= 20:
            return struct.unpack(">I", crc[8 + 16 : 8 + 20])[0]
    return None


def _split_folder_records(children):
    prefix, records, cur = [], [], None
    for ch in children:
        if ch[0] == "LIST" and ch[1] == "Item":
            if cur is not None:
                records.append(cur)
            cur = [_item_id_of(ch), ch, []]
        elif cur is None:
            prefix.append(ch)
        else:
            cur[2].append(ch)
    if cur is not None:
        records.append(cur)
    return prefix, records


def _flatten_folder_records(prefix, records):
    out = list(prefix)
    for _, item_node, meta in records:
        out.append(item_node)
        out.extend(meta)
    return out


def _find_all_blsi(buf):
    pos, out = 0, set()
    while True:
        idx = buf.find(b"blsi", pos)
        if idx == -1:
            break
        if idx + 12 <= len(buf) and struct.unpack(">I", buf[idx + 4 : idx + 8])[0] == 4:
            v = struct.unpack(">I", buf[idx + 8 : idx + 12])[0]
            if v != 0:
                out.add(v)
        pos = idx + 4
    return out


def restore_missing_blsi(donor_path, broken_path, out_path):
    """Transplant missing `blsi` Media Replacement items (and their parent folders, including
    mandatory `fvdv..fifl` folder-entry trailers) from `donor_path` into `broken_path`, writing
    `out_path` without re-serialising native After Effects chunks."""
    if os.path.exists(out_path):
        raise FileExistsError(f"Refusing to overwrite existing file: {out_path}")
    with open(donor_path, "rb") as f:
        raw_d = f.read()
    with open(broken_path, "rb") as f:
        raw_b = f.read()

    sz_b = struct.unpack(">I", raw_b[4:8])[0]
    end_b = 8 + sz_b + (sz_b & 1)
    tail_b = raw_b[end_b:]
    tree_b = _parse_rifx_containers(raw_b, 0, end_b)

    sz_d = struct.unpack(">I", raw_d[4:8])[0]
    end_d = 8 + sz_d + (sz_d & 1)
    tree_d = _parse_rifx_containers(raw_d, 0, end_d)

    proj_d = py_aep.parse(donor_path).project
    proj_b = py_aep.parse(broken_path).project
    items_d = {it.id: it for it in proj_d.items.values()}
    items_b = {it.id: it for it in proj_b.items.values()}

    rifx_d = {}

    def index_d(nodes):
        for n in nodes:
            if n[0] == "LIST" and n[1] == "Item":
                iid = _item_id_of(n)
                if iid is not None:
                    rifx_d[iid] = n
                for ch in n[4]:
                    if ch[0] == "LIST" and ch[1] == "Sfdr":
                        index_d(ch[4])
            elif n[4] is not None:
                index_d(n[4])

    index_d(tree_d)

    needed = set()
    q = [v for v in _find_all_blsi(raw_b) if v in items_d and v not in items_b]
    while q:
        iid = q.pop()
        if iid in needed or iid not in items_d:
            continue
        needed.add(iid)
        if iid in rifx_d:
            for sb in _find_all_blsi(rifx_d[iid][3]):
                if sb in items_d and sb not in needed:
                    q.append(sb)
        it = items_d[iid]
        if it.type_name == "Composition":
            for lyr in it.layers:
                src = getattr(lyr, "source", None)
                if src is not None and src.id not in needed:
                    q.append(src.id)
                tm = getattr(lyr, "track_matte_layer", None)
                if tm is not None:
                    tsrc = getattr(tm, "source", None)
                    if tsrc is not None and tsrc.id not in needed:
                        q.append(tsrc.id)

    missing_leaves = needed - set(items_b.keys())
    needed_all = set(missing_leaves)
    for iid in list(missing_leaves):
        pf = items_d[iid].parent_folder
        while pf is not None and pf.parent_folder is not None:
            needed_all.add(pf.id)
            pf = pf.parent_folder

    def filter_sub(node_d):
        if not any(ch[0] == "LIST" and ch[1] == "Sfdr" for ch in node_d[4]):
            return [node_d[0], node_d[1], node_d[2], node_d[3], None, False]
        new_ch = []
        for ch in node_d[4]:
            if ch[0] == "LIST" and ch[1] == "Sfdr":
                pre, recs = _split_folder_records(ch[4])
                kept = [[sid, filter_sub(si), sm] for sid, si, sm in recs if sid in needed_all and sid not in items_b]
                new_ch.append(["LIST", "Sfdr", 0, b"", _flatten_folder_records(pre, kept), True])
            else:
                new_ch.append([ch[0], ch[1], ch[2], ch[3], None, False])
        return ["LIST", "Item", 0, b"", new_ch, True]

    def merge_recs(c_b, c_d):
        pre_b, recs_b = _split_folder_records(c_b[4])
        _, recs_d = _split_folder_records(c_d[4])
        by_id_b = {r[0]: r for r in recs_b}
        new_recs = list(recs_b)
        added = 0
        for sid, nd, md in recs_d:
            if sid not in needed_all:
                continue
            if sid in by_id_b:
                nb = by_id_b[sid][1]
                sf_d = next((c for c in nd[4] if c[0] == "LIST" and c[1] == "Sfdr"), None)
                sf_b = next((c for c in nb[4] if c[0] == "LIST" and c[1] == "Sfdr"), None)
                if sf_d and sf_b:
                    sub = merge_recs(sf_b, sf_d)
                    if sub > 0:
                        nb[5] = True
                        c_b[5] = True
                        added += sub
            else:
                new_recs.append([sid, filter_sub(nd), md])
                c_b[5] = True
                added += 1
        if c_b[5]:
            c_b[4] = _flatten_folder_records(pre_b, new_recs)
        return added

    fold_d = next(n for n in tree_d[0][4] if n[0] == "LIST" and n[1] == "Fold")
    fold_b = next(n for n in tree_b[0][4] if n[0] == "LIST" and n[1] == "Fold")
    merge_recs(fold_b, fold_d)
    fold_b[5] = True
    tree_b[0][5] = True

    out_bytes = _pack_node(tree_b[0]) + tail_b
    with open(out_path, "wb") as f:
        f.write(out_bytes)
    print(f"Restored {len(missing_leaves)} items (+{len(needed_all - missing_leaves - set(items_b.keys()))} folders) -> {out_path}")
    return len(missing_leaves)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__.strip())
    mode = sys.argv[1]
    if mode == "audit" and len(sys.argv) == 3:
        sys.exit(cmd_audit(sys.argv[2]))
    elif mode == "check" and len(sys.argv) == 4:
        sys.exit(cmd_check(sys.argv[2], sys.argv[3]))
    elif mode == "restore" and len(sys.argv) == 5:
        restore_missing_blsi(sys.argv[2], sys.argv[3], sys.argv[4])
        sys.exit(cmd_audit(sys.argv[4]))
    else:
        sys.exit(__doc__.strip())
