# /// script
# dependencies = ["py-aep @ git+https://github.com/forticheprod/aep_parser@e12a451c35bacd3f34a080090265f9370e66162b"]
# ///
"""Semantic diff of two .aep files: items, comp settings, layers (timing, switches, parent, source),
every footage source setting (PSD layer pick, alpha, interpretation), and every property value /
keyframe / expression. Prints only differences.
Usage: uv run aep_diff.py OLD.aep NEW.aep [--root OLD_DIR=NEW_DIR]
--root rewrites file paths under OLD_DIR to NEW_DIR before comparing, so a correct relink prints nothing."""
import sys, py_aep

def r(v):
    if isinstance(v, float): return round(v, 3)
    if isinstance(v, (list, tuple)): return tuple(r(x) for x in v)
    if v is None or isinstance(v, (int, str, bool)): return v
    if hasattr(v, "text"):
        return ("TextDocument", v.text, getattr(v, "font", ""), r(getattr(v, "font_size", None)), r(getattr(v, "fill_color", None)))
    return type(v).__name__  # opaque objects (shapes): compare type only

def ipath(it):
    parts = []; f = it.parent_folder
    while f is not None and f.parent_folder is not None:
        parts.append(f.name); f = f.parent_folder
    return "/".join(reversed(parts))

def props(node, pre, out):
    for q in getattr(node, "properties", []) or []:
        key = f"{pre}/{q.match_name}"
        if hasattr(q, "keyframes") and hasattr(q, "value"):
            try: kf = q.keyframes or []
            except Exception: kf = []
            sig = {"name": q.name, "enabled": getattr(q, "enabled", None)}
            try: sig["expr"] = q.expression or ""
            except Exception: pass
            if kf:
                sig["keys"] = tuple((r(k.time), r(getattr(k, "value", None)), str(getattr(k, "in_interpolation_type", "")), str(getattr(k, "out_interpolation_type", ""))) for k in kf)
            else:
                try: sig["value"] = r(q.value)
                except Exception: sig["value"] = "?"
            if q.match_name == "ADBE Layer Source Alternate":
                alt = getattr(q, "alternate_source", None)
                blsi = getattr(getattr(q, "_blsi", None), "value", 0) or 0
                sig["alt"] = alt.name if alt is not None else (f"MISSING_ID:{blsi}" if blsi else None)
            # disambiguate repeated match names (effects, shape groups)
            k2 = key; n = 2
            while k2 in out: k2 = f"{key}#{n}"; n += 1
            out[k2] = sig
        else:
            k2 = key; n = 2
            while k2 in out: k2 = f"{key}#{n}"; n += 1
            out[k2] = {"group": q.name, "enabled": getattr(q, "enabled", None)}
            props(q, k2, out)

LAYER_ATTRS = ["name", "start_time", "in_point", "out_point", "enabled", "audio_enabled", "solo", "shy", "locked",
               "label", "blending_mode", "adjustment_layer", "guide_layer", "three_d_layer", "collapse_transformation",
               "motion_blur", "track_matte_type", "comment", "stretch", "time_remap_enabled", "quality"]

ROOT = None

def snap(path):
    p = py_aep.parse(path).project
    items = {}
    comps = {}
    for it in (p.items.values() if isinstance(p.items, dict) else p.items):
        key = (it.type_name, ipath(it), it.name)
        d = {}
        if it.type_name == "Composition":
            for a in ("width", "height", "duration", "frame_rate", "pixel_aspect", "bg_color", "work_area_start", "work_area_duration"):
                d[a] = r(getattr(it, a, None))
            layers = []
            for l in it.layers:
                ls = {a: r(str(getattr(l, a, None)) if a in ("label", "blending_mode", "track_matte_type", "quality") else getattr(l, a, None)) for a in LAYER_ATTRS}
                ls["source"] = getattr(getattr(l, "source", None), "name", None)
                ls["parent"] = getattr(getattr(l, "parent", None), "name", None)
                ls["matte"] = getattr(getattr(l, "track_matte_layer", None), "name", None)
                pr = {}; props(l, "", pr)
                layers.append((ls, pr))
            comps[(ipath(it), it.name)] = layers
        else:
            for a in ("width", "height", "duration", "frame_rate"):
                d[a] = r(getattr(it, a, None))
            for a in ("pixel_aspect", "label", "comment"):
                d[a] = str(getattr(it, a, None))
            ms = getattr(it, "main_source", None)
            if ms is not None:
                d["source_type"] = type(ms).__name__
                for a in dir(ms):
                    if a.startswith("_") or a in ("file", "file_names"): continue
                    try: v = getattr(ms, a)
                    except Exception: continue
                    if callable(v): continue
                    d["src." + a] = r(v) if isinstance(v, (int, float, str, bool, list, tuple, type(None))) else (dict(v) if isinstance(v, dict) else str(v))
                f = getattr(ms, "file", None)
                f = f and str(f)
                if f and ROOT and f.startswith(ROOT[0]): f = ROOT[1] + f[len(ROOT[0]):]
                d["file"] = f
                d["file_names"] = str(getattr(ms, "file_names", None))
        items[key] = d
    return items, comps

def lkey(ls): return ls["name"]

def main(a, b):
    ia, ca = snap(a); ib, cb = snap(b)
    for k in sorted(set(ia) - set(ib), key=str): print("ITEM REMOVED", k)
    for k in sorted(set(ib) - set(ia), key=str): print("ITEM ADDED  ", k, ib[k])
    for k in sorted(set(ia) & set(ib), key=str):
        for f in ia[k]:
            if ia[k][f] != ib[k].get(f): print("ITEM CHANGED", k, f, ia[k][f], "->", ib[k].get(f))
    for ck in sorted(set(ca) & set(cb), key=str):
        la, lb = ca[ck], cb[ck]
        names_a = [lkey(x[0]) for x in la]; names_b = [lkey(x[0]) for x in lb]
        if names_a != names_b:
            sa, sb = set(names_a), set(names_b)
            for n in names_a:
                if n not in sb: print(f"[{ck[1]}] LAYER REMOVED  {n}")
            for i, n in enumerate(names_b):
                if n not in sa: print(f"[{ck[1]}] LAYER ADDED    #{i+1} {n}  {lb[i][0]}")
            common_a = [n for n in names_a if n in sb]; common_b = [n for n in names_b if n in sa]
            if common_a != common_b: print(f"[{ck[1]}] LAYER ORDER CHANGED among shared layers")
        used = {}
        ib_by = {}
        for i, (ls, pr) in enumerate(lb): ib_by.setdefault(lkey(ls), []).append((i, ls, pr))
        cnt = {}
        for ls, pr in la:
            n = lkey(ls); j = cnt.get(n, 0); cnt[n] = j + 1
            if n not in ib_by or j >= len(ib_by[n]): continue
            _, ls2, pr2 = ib_by[n][j]
            for f in ls:
                if ls[f] != ls2.get(f): print(f"[{ck[1]}] {n} :: {f} {ls[f]} -> {ls2.get(f)}")
            for pk in sorted(set(pr) | set(pr2)):
                if pr.get(pk) != pr2.get(pk):
                    if pk not in pr: print(f"[{ck[1]}] {n} :: +{pk} {pr2[pk]}")
                    elif pk not in pr2: print(f"[{ck[1]}] {n} :: -{pk}")
                    else:
                        d = {f: (pr[pk].get(f), pr2[pk].get(f)) for f in set(pr[pk]) | set(pr2[pk]) if pr[pk].get(f) != pr2[pk].get(f)}
                        print(f"[{ck[1]}] {n} :: {pk} {d}")
    for ck in sorted(set(cb) - set(ca), key=str):
        print(f"NEW COMP {ck}: layers", [(x[0]["name"], x[0]["source"], x[0]["in_point"], x[0]["out_point"]) for x in cb[ck]])

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--root" in args:
        i = args.index("--root"); ROOT = tuple(args[i + 1].split("=", 1)); del args[i:i + 2]
    main(args[0], args[1])
