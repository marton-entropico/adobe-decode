# AGENTS.md — edit, clean up and render After Effects projects without After Effects

You are an LLM helping a designer with an After Effects project (`.aep`). You work in a terminal. You read and edit the project file directly with the Python library `py_aep`, and you render with `aerender` in the background while the designer keeps working.

Every claim below is marked:

- **[verified]** — run on macOS on 2026-11-17 with `uv` 0.12.5 and After Effects 2026, on a small test project (26.0) and on a real production project (419 comps, 270 effects, 13 text layers) saved by After Effects 2025, 2026 and 2027. For edits, "verified" means: saved, re-read, and then rendered by `aerender`, which has to open the file in After Effects to render it.
- **[unverified]** — from documentation or memory, not run here.

`py_aep` version: everything was first proven on 0.17.0. On 2026-11-26 the pin moved to 0.20.0, and these were run again on it (new project, saved, re-read, rendered by After Effects 2026): every line of "Verified edits", adding effects with and without the effects seed, PNG import and replace (also rendered by 2027), and editing a file saved by 2027. Anything else marked verified was proven on 0.17.0 and not run again.

Nothing in this file has been run on Windows. Every Windows line is **[unverified]**.

## Guardrails

1. **Never open, script or automate After Effects.** No `osascript`, no ExtendScript, no MCP into After Effects.
2. **Never write to the file the designer gave you.** Copy it, edit the copy, save under a new versioned name (`project_v002.aep`, `_v003`, ...). `py_aep` refuses to save over an existing file.
3. **Only edit files saved by After Effects 2024, 2025, 2026 or 2027** (version `24.x`, `25.x`, `26.x`, `27.x`). Check first. Most edits here were proven on 2026; on 2025 and 2027 only reading, text changes, effect removal and adding effects were proven, and on 2024 only reading and adding effects, so treat everything else on those three as untested (rule 6). For older or newer versions say: "That can't be done without After Effects."
4. **Ask before anything that removes or overwrites.** Show the exact list first, wait for a yes, then do it. This covers:
   - removing items, comps, layers, effects, keyframes or markers inside the project, including "remove unused footage" and "reduce project";
   - moving, renaming or deleting files on disk. Prefer copying footage over moving it;
   - writing to a path that already exists, including render outputs (`aerender` overwrites silently);
   - deleting earlier versions or renders.
5. **Check every edit before you report it.** Re-read the saved file and confirm your values are there, then run a short `aerender` test render (Step 5). If either fails, say so, name the error, and stop. The designer still has the original.
6. **Say how sure you are.** Edits in the "verified" table: just do them. Edits in the "untested" list: do them on the copy, run the checks in rule 5, and tell the designer the edit type is untested and they should look at the result. Edits in the "not possible" list: "That can't be done without After Effects."
7. **Report in the designer's terms**: what changed, as values they can check, and the name of the file you wrote.

## How a project is put together

- A **project** is a tree of **items**, the same thing the Project panel shows. An item is a **folder**, a **comp**, or a **footage item**. Each item has a name and a parent folder; the top is the root folder.
- A **footage item** points at a file on disk by absolute path (or is a solid or placeholder with no file). The media is not inside the `.aep`. If the file is moved, the item goes missing until it is relinked.
- A **comp** has a size, frame rate, duration and a list of **layers**, top of the timeline first.
- A **layer** uses one item as its source (footage, a solid, or another comp, which is a precomp), or is a text, shape, null, camera or light layer with no source. Deleting an item that layers use breaks those layers, so check where it is used first.
- Every layer has **property groups**: Transform, Effects, Masks, and for text and shape layers their own contents. A **property** holds either one static value or **keyframes** (time in seconds, value). Properties are addressed by **match name**, a fixed internal name such as `ADBE Position`, not the name shown in the interface.
- An **expression** is stored as text on a property. `py_aep` can read it but cannot evaluate it; a property with an expression reports its stored value, not the expression's result.
- The **render queue** is stored in the project. Output and render templates are not; they live in each machine's After Effects preferences.
- Third-party plugin settings are stored as private data. Leave them alone; they pass through a save untouched.

## Setup

You need `uv`. It fetches Python and `py_aep` (version 0.20.0, from PyPI) on first run.

macOS:

```sh
uv --version                                        # [verified]
curl -LsSf https://astral.sh/uv/install.sh | sh     # [unverified] only if uv is missing
```

Windows (PowerShell), all **[unverified]**:

```powershell
uv --version
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

There is no separate install step for `py_aep`. Put this header at the top of every script and run it with `uv run script.py` **[verified]**:

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["py-aep==0.20.0"]
# ///
```

## Step 1 — copy the project

```sh
cp -n "/path/to/project.aep" "/path/to/work/project.aep"                 # macOS [verified]
```

```powershell
Copy-Item "C:\path\to\project.aep" "C:\path\to\work\project.aep"         # Windows [unverified]
```

Footage is found by absolute path, so the copy can sit in another folder on the same machine. **[verified]**

## Step 2 — check the version and look inside

Save as `inspect_aep.py` **[verified]**:

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["py-aep==0.20.0"]
# ///
"""Usage: uv run inspect_aep.py <file.aep> [comp name]"""
import collections, sys
import py_aep

app = py_aep.parse(sys.argv[1])
project = app.project
only = sys.argv[2] if len(sys.argv) > 2 else None
print("After Effects version:", app.version)      # 27.x = AE 2027, 26.x = 2026, 25.x = 2025
if only is None:
    print("footage:", len(project.footages),
          "missing:", sum(1 for f in project.footages if f.footage_missing),
          "unused:", sum(1 for f in project.footages if not f.used_in))
    print("folders:", [(f.name, f.num_items) for f in project.folders])
for comp in project.compositions:
    if only is None:
        kinds = collections.Counter(type(l).__name__ for l in comp.layers)
        print(f"comp {comp.name!r}: {comp.duration:g} s, {comp.frame_rate:g} fps, {comp.width}x{comp.height}, "
              f"layers={dict(kinds)}, used in={[c.name for c in comp.used_in]}")
    elif comp.name == only:
        for n, layer in enumerate(comp.layers, 1):
            fx = [e.match_name for e in layer.effects.properties] if getattr(layer, "effects", None) else []
            print(f"layer {n} {type(layer).__name__} {layer.name!r} in={layer.in_point:g} out={layer.out_point:g} effects={fx}")
            for p in layer.transform.properties:
                if hasattr(p, "keyframes"):
                    keys = [(k.time, k.value) for k in p.keyframes]
                    print(f"    {p.match_name:24} {p.value}" + (f"  keys={keys}" if keys else ""))
```

```sh
uv run inspect_aep.py "/path/to/work/project.aep"                # whole project
uv run inspect_aep.py "/path/to/work/project.aep" "Comp name"    # one comp, layer by layer
```

## Step 3 — edit and save a new version

Every edit script has this shape **[verified]**. Put the edits between the two marked lines.

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["py-aep==0.20.0"]
# ///
import os, re, sys
import py_aep

src = sys.argv[1]
app = py_aep.parse(src)
if app.version.split(".")[0] not in ("24", "25", "26", "27"):
    sys.exit(f"{src} was saved by After Effects {app.version}; only 24.x to 27.x are supported")
project = app.project

def item(name):
    hits = [i for i in project.items.values() if i.name == name]
    if len(hits) != 1:
        sys.exit(f"{len(hits)} project items named {name!r}; need exactly 1")
    return hits[0]

def prop(layer, match_name):
    return next(p for p in layer.transform.properties if p.match_name == match_name)

# ---- edits start ----
comp = item("Comp name")
layer = comp.layers[0]
prop(layer, "ADBE Opacity").value = 50.0
# ---- edits end ----

stem, ext = os.path.splitext(src)
stem = re.sub(r"_v\d{3}$", "", stem)
n = 2
while os.path.exists(f"{stem}_v{n:03d}{ext}"):
    n += 1
out = f"{stem}_v{n:03d}{ext}"
project.save(out)
print(out)
```

```sh
uv run edit.py "/path/to/work/project.aep"     # writes project_v002.aep, then _v003, ...
```

### Verified edits

Each line below was saved, re-read and rendered. Text changes were also proven on text layers authored in After Effects, in 2025, 2026 and 2027 files.

```python
# Project panel
item("Old name").name = "New name"                           # rename any item
comps = project.root_folder.add_folder("01_COMPS")           # new folder
video = comps.add_folder("video")                            # nested folder
item("Comp name").parent_folder = comps                      # move an item into a folder
item("clip.mp4").replace("/new/absolute/path/clip.mp4")      # relink footage to another file
item("Old comp").remove()                                    # ASK FIRST. delete an item
project.remove_unused_footage()                              # ASK FIRST. returns how many were removed
project.reduce_project(with_alternate_sources([item("Deliverable")]))  # ASK FIRST. bare reduce_project drops Essential Property Media Replacement items — see "Essential Properties" below

# Comp
copy = comp.duplicate(); copy.name = "Comp name_alt"
copy.duration = 2.0                                          # seconds
copy.frame_rate = 25

# Layers (comp.layers is timeline order, top first)
dup = layer.duplicate(); dup.name = "copy"
dup.in_point = 1.0                                           # seconds
solid = comp.add_solid([1.0, 0.0, 0.0], "Red Solid", 720, 1280, 1.0)   # colour 0-1, name, width, height, pixel aspect
solid.move_to_end()                                          # send to the bottom
comp.add_null()
comp.layers[0].remove()                                      # ASK FIRST. delete a layer

# Transform: static values and keyframes
prop(layer, "ADBE Scale").value = [50.0, 50.0, 100.0]        # no keyframes on this property
opacity = prop(layer, "ADBE Opacity")
opacity.set_value_at_time(0.0, 100.0)                        # adds a keyframe, or changes the one at that time
opacity.set_value_at_time(2.0, 20.0)
prop(layer, "ADBE Position").set_value_at_time(0.0, [200.0, 640.0, 0.0])

# Text
text_layer = comp.add_text("Hello")
for tl in comp.text_layers:                                  # change many text layers in one pass
    tl["ADBE Text Properties"]["ADBE Text Document"].value.text = "New copy"

# Effects
for fx in list(layer.effects.properties):                    # ASK FIRST. remove effects from a layer
    print(fx.match_name); fx.remove()
if layer.effects.can_add_property("ADBE Gaussian Blur 2"):   # True for the 344 effects that come with After Effects; see "Adding any effect" below
    blur = layer.effects.add_property("ADBE Gaussian Blur 2")
    next(p for p in blur.properties if p.match_name == "ADBE Gaussian Blur 2-0001").value = 25.0   # blurriness
```

### Adding any effect

`py_aep` 0.20.0 adds any of the 344 effects that come with After Effects, by match name or by the name shown in the interface, also in a project that never used them. No seed is needed. **[verified]** on a new project: Invert, Tint and Gaussian Blur rendered by After Effects 2026 and 2027; Fill, Curves and Levels added and re-read only.

- It refuses an effect newer than the file's After Effects version (Unmult in a file older than 2026). **[unverified]**, from `py_aep`'s notes.
- A new effect starts from After Effects 2026's defaults whatever the file's version: Gaussian Blur's Blurriness starts at 25, where 2024 started it at 0. Set the values you need. **[unverified]**, from `py_aep`'s notes.

Effects `py_aep` does not ship can be added only if the project already uses them. The effects seed closes that gap for the rest of what a standard install lists: the Cycore effects (`CC ...`, `CS ...`), Keylight, Cryptomatte, EXtractoR, IDentifier, the Mocha effects and the pseudo effects behind text and shape presets, 97 to 113 effects depending on the year. The folder `effects_seed/` holds one project per After Effects version with every installed effect applied once (`AllEffects_AE2024.aep` ... `AllEffects_AE2027.aep`), and `tools/effects_seed.py` makes their definitions available to the project you are editing:

```python
import sys
sys.path.insert(0, "/path/to/adobe-decode/aep-decode/tools")     # this repo's tools folder
import effects_seed
effects_seed.load_seed(project, 2026)                 # the seed matching the file's version: 24.x -> 2024, ... 27.x -> 2027
layer.effects.add_property("CC Toner")
```

- `load_seed(project, year)` adds only what `py_aep` does not ship and the project does not already hold, and returns how many (2024: 97, 2025: 101, 2026: 105, 2027: 113, into a new project). **[verified]** CC Toner rendered by After Effects 2026 and 2027, CC Page Turn by 2026.
- What each effect's parameters are called, their types, defaults, ranges and dropdown options: `effects_seed/effects_AE<year>.json` (all ~440 effects of that year, shipped by `py_aep` or not). What changed between versions: `effects_seed/effects_diff.md`.
- Most effects have not each been rendered: tell the designer which effects you added and ask them to look. Effects that store extra data (Curves, Levels) are the most likely to need care.
- Not addable at all: Cineware (needs Cinema 4D) and third-party plugins the project does not already use.
- A new After Effects version needs a new seed for the effects `py_aep` does not ship, and making one needs After Effects: "That can't be done without After Effects" until someone makes one.

Notes, all **[verified]**:

- Transform match names: `ADBE Anchor Point`, `ADBE Position`, `ADBE Scale`, `ADBE Opacity`, `ADBE Rotate Z` (2D rotation), `ADBE Rotate X`, `ADBE Rotate Y`, `ADBE Orientation`. Position, scale and anchor point take `[x, y, z]`, also on 2D layers. Opacity and scale are percent.
- On a property that has keyframes, use `set_value_at_time`, not `.value`.
- `can_add_property` tells you whether an effect can be added (see "Adding any effect"). Effect parameters are addressed by match name, the effect's match name plus a number (`-0001`, `-0002`, ...); print them, or look them up in `effects_seed/effects_AE<year>.json`.
- Effect removal was saved, re-read and rendered without error in 2025, 2026 and 2027 files; the difference in the picture was too subtle to confirm by eye, so look at the result.
- Changing text does not resize or reposition anything. Longer copy can overlap its neighbours; say so.
- Many comps can share one name (the production project has 12 called the same). Find the one you mean by where it sits or what it contains, and address it by `comp.id`, not by name.
- Text must be changed in place with `.value.text = ...`. Assigning a new value to the text property raises an error.
- Before any "ASK FIRST" line, print what it would remove and show the designer. Examples:
  `[f.name for f in project.footages if not f.used_in]` for unused footage; `[c.name for c in item("clip.mp4").used_in]` for where an item is used.

### PNG footage (import and replace)

`project.import_file(ImportOptions("/abs/path/art.png"))` and `item.replace("/abs/path/other.png")` need nothing extra on `py_aep` 0.20.0. **[verified]** 8-bit RGBA PNGs: imported, replaced with another PNG and replaced with the same file, rendered by After Effects 2026 and 2027 with correct alpha. Unverified: 16-bit, greyscale and palette PNGs; PNG sequences.

On `py_aep` 0.17.0 the same import crashed After Effects 2027 on render, and `tools/fix_png.py` repaired it. The tool is kept for scripts still on 0.17.0 (the psd-decode builder) and does nothing on 0.20.0.

### Relinking footage that is one layer of a PSD or Illustrator file

A footage item can point at a single layer of a layered file (the Project panel shows it as `LAYER/file.psd`; `item.main_source.layer_name` is set). Relink it with the layer kept:

```python
from py_aep.models.import_options import CURRENT_VALUE
src = item.main_source
if getattr(src, "layer_name", None):
    item.replace(new_path, layer_index=CURRENT_VALUE)    # same layer of the file at its new place
else:
    item.replace(new_path)
```

Plain `item.replace(new_path)` on such an item swaps in the merged document: the layer loses its transparency and renders as an opaque box. `py_aep` reads the same alpha settings before and after, so the mistake only shows in a render. **[verified]** 2026-11-26 on `py_aep` 0.20.1.dev4 (commit 38d6b36; 0.20.0 has the same `layer_index` argument): a production project copied to another disk, 113 footage items repointed, 91 of them single layers of PSD and Illustrator files; After Effects 2027 rendered the frame like the delivered render. With plain `replace` the same project rendered its snowflake layers as black squares.

`py_aep` after 0.20.0 (4 commits to 24 Nov 2026: faster save, reading the file into memory, RotoBezier handles, auto-orient on new lights and cameras) changes nothing these notes rely on; the pin stays at 0.20.0.

### Building comps from a designer PSD

A designer PSD (artboards, smart objects) becomes a folder per artboard: the reference frame Photoshop rendered, one PNG per raster layer, and `layers.json` holding every vector path, text setting and placement in document pixels. A comp is then built from that folder: vectors become shape layers, text stays editable, images are PNG footage. The protocol, tools and what's verified are in psd-decode (`../psd-decode/`, tools in `../psd-decode/tools/`; `github.com/martonstudio/adobe-decode`); working rules in `../photoshop.md`.

What this repo supplies to that build: shape layers from Bezier data (`Shape(vertices, in_tangents, out_tangents, closed)` plus a Fill whose `ADBE Vector Fill Rule` is 1 nonzero / 2 even-odd), text layers (`add_text`, `add_box_text` with `box_text_pos`), and PNG footage (through `tools/fix_png.py` while that builder is on `py_aep` 0.17.0). **[verified]** AE 2027, a commercial job's end frame: every area within 1 px of Photoshop's frame, checked on a lossless TIFF render.

### Effects that point at a layer

Some effects store a layer id in a parameter: a visible one (CC Page Turn's Back Page, a layer dropdown) or a hidden one (CC Page Turn links to its own layer in its first, hidden parameter `-0000`). These are ordinary parameters, listed in the effect's `parT` definitions; there is no opaque plugin data.

- On `py_aep` 0.20.0, `add_property` points the effect's link to its own layer at the layer it is added to and clears links to any other layer. CC Page Turn added from the effects seed to a layer in a new comp rendered in After Effects 2026 with no "Can't find layer ID" error, and so did a `layer.copy_to_comp(comp)` of that layer. **[verified]** (On 0.17.0 the stored layer id was copied as it was and the render stopped with that error.)
- `layer.copy_to_comp(comp)` now clears the copy's parent and its effects' links to other layers, like After Effects' own copy; `layer.duplicate()` keeps them. **[unverified]**, from `py_aep`'s notes.
- Writing a layer id into a layer parameter (CC Page Turn's Back Page, Set Matte's layer) with `py_aep`: untested.

CC Page Turn parameters, by match name `CC Page Turn-00NN`: `08` Controls (1 Classic UI, 2 separator, 3 Top Left, 4 Top Right, 5 Bottom Left, 6 Bottom Right Corner), `01` Fold Position, `02` Fold Direction, `03` Fold Radius, `04` Light Direction, `07` Render, `05` Back Page, `09` Back Opacity, `06` Paper Color. In a corner mode Fold Position is where the corner is dragged to and the fold sits halfway between, so a page that is fully away needs the corner dragged about two frame diagonals. **[verified by render]**

### Essential Properties and Media Replacement (`ADBE Layer Overrides`)

When a precomp exposes controls through the Essential Graphics panel, each layer using that precomp holds per-instance overrides under `ADBE Layer Overrides` (UI name `"Essential Properties"`): text (`ADBE EP Text Document`), scalar/vector/colour overrides (`ADBE Opacity`, `ADBE Vector Rect Size`, `ADBE Vector Fill Color`, ...), and Media Replacement slots (`ADBE Layer Source Alternate`). **[verified]**

- **No-op round-trip:** `py_aep` 0.20.0 preserves Essential Graphics controller definitions (`LIST:CIFO`, `LIST:CIF2`, `LIST:CIF3`), layer override links (`LIST:OvG2`), and media-replacement `blsi` IDs byte-for-byte on `parse()` + `save()`. **[verified]**
- **Reading and setting Media Replacement slots:** on an `ADBE Layer Source Alternate` property, `prop.value` is always `None`. The replacement item is stored as a 4-byte item ID in `blsi` (pointing to a wrapper `CompItem` that After Effects creates inside a `Media Replacement Comps` folder, which in turn contains the replacement `FootageItem`), and `py_aep` exposes it on `prop.alternate_source` (read/write on existing slots; returns `None` when unset or when the target item ID is missing from `project.items`). **[verified]**
- **Critical bug in `project.reduce_project()` and `item.used_in`:** `CompItem._source_ids_for_linking()` in `py_aep` 0.20.0 scans only `ldta.source_id` (`layer.source`) and ignores `blsi`. As a result:
  1. Bare `project.reduce_project([comp])` treats every `Media Replacement Comps` wrapper comp as unused and deletes both the wrapper comps and their footage items, leaving dangling non-zero `blsi` IDs on the layers so every Essential Property media slot silently falls back to the precomp's default image/clip in renders. **[verified by render]** (2026-12-22, AE 2026.5.4: 103 items deleted across 5 `Media Replacement Comps` folders; restoring those items fixed all 69 live avatar/video slots.)
  2. `wrapper_comp.used_in` is always `[]`, so never delete comps solely because `not comp.used_in`, and if `alternate_source` points directly at a `FootageItem`, `project.remove_unused_footage()` will delete it as well. **[verified]**
- **Safe `reduce_project` helper** — expand root comps with every `alternate_source` item before calling `reduce_project` **[verified]**:

```python
from py_aep.models.items.composition import CompItem

def with_alternate_sources(roots):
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
                for pg in getattr(lyr, "properties", []) or []:
                    if pg.match_name in ("ADBE Layer Overrides", "ADBE Source Options Group"):
                        for p in getattr(pg, "properties", []) or []:
                            alt = getattr(p, "alternate_source", None)
                            if alt is not None and alt.id not in keep:
                                queue.append(alt)
    return list(keep.values())

project.reduce_project(with_alternate_sources([item("Deliverable")]))
```

- **Operations that preserve Essential Properties in `py_aep` 0.20.0:** no-op `parse()` + `save()`, `layer.duplicate()`, `layer.copy_to_comp(comp)`, `comp.duplicate()`, `project.consolidate_footage()`, and `project.remove_unused_footage()` (while the `Media Replacement Comps` wrapper comps exist) all preserve `ADBE Layer Overrides` values, `ADBE EP Text Document` text, and `blsi` targets intact. **[verified]**
- **Guard tool (`tools/essential_props.py`):** use `safe_reduce_project(project, [comp])` (or `with_alternate_sources`) instead of bare `project.reduce_project()`, and run `uv run tools/essential_props.py check OLD.aep NEW.aep` alongside `uv run tools/aep_diff.py OLD.aep NEW.aep` after saving (`essential_props.py audit FILE.aep` flags dangling `blsi` IDs; `essential_props.py restore DONOR.aep BROKEN.aep OUT.aep` grafts stripped `Media Replacement Comps` back at the RIFX container level without re-serialising native AE chunks). **[verified]**
- **Pre-render swaps drop overrides:** calling `layer.replace_source(footage_item)` to swap a precomp layer for a pre-rendered `.mov` discards per-instance `ADBE Layer Overrides` (footage layers have no Essential Graphics controllers, collapsing all instances to one state). Never pre-render-swap a precomp layer that carries active overrides; pre-render inside the precomp or bake each overridden instance separately. **[verified]**

### Gotchas found in production (MLA15, Nov 2026) **[verified by render]**

- `prop.remove_all_keys()` followed by a static `prop.value = ...` leaves After Effects rendering the old keyframes. Keep the keys and set each key's value instead, or replace them with new keys.
- `layer.stretch = ...` set after keys exist scales the key times with it. Set stretch before adding keys.
- `item.used_in` is linked once per parse. After removing layers or comps, save, parse again, then decide what footage is unused.
- `ImportAsType.PROJECT` is not supported: one .aep cannot be imported into another. Replay the other file's changes instead (diff, rebuild, copy transforms by layer name).
- Layer styles (Drop Shadow etc.) can be switched on although py_aep guards `enabled`: AE stores all ten styles as identical groups and the flag is the only difference (bypass the descriptor's validator for that write). Rendered correctly in AE 2026.

### Tidying footage on disk

To gather stray footage into a folder next to the project: copy each file (do not move it), then relink the item to the copy with `.replace(new_path)` (keep the layer for single-layer PSD/AI items, see "Relinking footage that is one layer" above), then save a new version. Copy and relink are each **[verified]**; a whole-project gather has not been run. Moving or deleting the old files is a separate step that needs the designer's yes.

### Untested here — do it on the copy, check it, tell the designer it is untested

`py_aep` offers these, but they have not been run in this repo: effect parameter values other than the one above, masks, shape layer contents, writing expressions, markers, `project.replace_font(...)`, `project.consolidate_footage()`, `project.import_file(...)` of anything but PNG, layer parenting, time remap, adding render queue items.

New in `py_aep` 0.18.0 to 0.20.0, also not run here: reading a Curves effect's curves (`Property.value` on Curves, read-only); importing MXF, MPEG transport streams (`.ts`, `.m2ts`, `.mts`) and Canon `.crw`; layered `.ai` and `.pdf` import as a comp with cropped layers; `layer.source_rect_at_time(...)` on text and shape layers; setting one axis with `position.value[0] = 960`; files saved by After Effects CC 12; `platform="windows"` or `"macos"` on `py_aep.parse` to write paths for the other system.

Changed behaviour to know when moving a script from 0.17.0, from `py_aep`'s notes: `layer.transform.position = [...]` now raises an error (assign `.value`); `py_aep.new(version)` wants the full form `"26.0x67"`; `Application.build_number` is a number; setting `time_span_start` on a render queue item keeps its duration.

### Not possible

- Adding an effect that `py_aep` does not ship and that is neither in the project nor in the effects seed (third-party plugins, Cineware): `py_aep` refuses it. **[verified]** on 0.17.0.
- Seeing what a frame looks like, what an expression evaluates to, or what an effect outputs. Render with `aerender` and look at the result instead.
- Editing third-party plugin settings.
- Files saved by versions other than After Effects 2024, 2025, 2026 and 2027.

For these: "That can't be done without After Effects."

## Step 4 — re-read the saved file

```sh
uv run inspect_aep.py "/path/to/work/project_v002.aep" "Comp name"     # [verified] your values must be in this output
```

## Step 5 — render with aerender

`aerender` ships with After Effects. It renders the `.aep` saved on disk and starts its own After Effects process, about 15 s of start-up per call. Use the `aerender` of the same year as the file; 2025, 2026 and 2027 each rendered their own file. **[verified]**

```sh
ls -d /Applications/Adobe\ After\ Effects*                        # macOS [verified] which years are installed
"/Applications/Adobe After Effects 2026/aerender" -help           # macOS [verified]
```

```powershell
& "C:\Program Files\Adobe\Adobe After Effects 2026\Support Files\aerender.exe" -help     # Windows [unverified]
```

**If the comp's name is not unique, `aerender -comp` renders the first comp with that name, which may not be yours, and reports success.** **[verified]** Make a render-only copy in which your comp has a unique name, and render that. Save as `render_copy.py` **[verified]**:

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["py-aep==0.20.0"]
# ///
"""Usage: uv run render_copy.py <src.aep> <comp id> <out.aep>"""
import sys
import py_aep

src, comp_id, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
project = py_aep.parse(src).project
print("comps sharing this name:", [c.id for c in project.compositions if c.name == project.items[comp_id].name])
project.items[comp_id].name = "RENDER_TARGET"
project.save(out)
```

```sh
uv run render_copy.py "/path/to/work/project_v002.aep" 19285 "/path/to/work/project_v002_render.aep"
```

Then pass `-comp RENDER_TARGET`. The render-only copy is not a version for the designer; do not hand it over.

**Test render** after every edit: three frames spread over 1.5 s. If After Effects cannot open the file, this is where it shows. **[verified]**

```sh
"/Applications/Adobe After Effects 2026/aerender" \
  -project "/path/to/work/project_v002.aep" -comp "Comp name" \
  -s 0 -e 44 -i 15 \
  -OMtemplate "H.264 - Match Render Settings - 15 Mbps" \
  -output "/path/to/work/project_v002_test.mp4" > "/path/to/work/project_v002_test.log" 2>&1
grep -E "aerender ERROR|Finished composition" "/path/to/work/project_v002_test.log"
```

**Full render in the background** so the designer can keep working. **[verified]**

```sh
nohup "/Applications/Adobe After Effects 2026/aerender" \
  -project "/path/to/work/project_v002.aep" -comp "Comp name" \
  -OMtemplate "H.264 - Match Render Settings - 15 Mbps" \
  -output "/path/to/work/project_v002.mp4" > "/path/to/work/project_v002_render.log" 2>&1 &
```

Check on it whenever asked **[verified]**:

```sh
grep -E "\([0-9]+\): [0-9]+ Seconds" "/path/to/work/project_v002_render.log" | tail -1    # last frame done
grep -E "aerender ERROR|Finished composition" "/path/to/work/project_v002_render.log"       # finished or failed
```

Windows background render, **[unverified]**:

```powershell
Start-Process -FilePath "C:\Program Files\Adobe\Adobe After Effects 2026\Support Files\aerender.exe" `
  -ArgumentList '-project "C:\work\project_v002.aep" -comp "Comp name" -OMtemplate "H.264 - Match Render Settings - 15 Mbps" -output "C:\work\project_v002.mp4"' `
  -RedirectStandardOutput "C:\work\project_v002_render.log" -WindowStyle Hidden
```

Flags:

- `-project`, `-comp`, `-output`: full paths. **[verified]**
- `-s`, `-e`: first and last frame, both included; `-s 0 -e 59` is 60 frames. Leave both out for the whole comp. `-i 15` renders every 15th frame. **[verified]**
- `-OMtemplate`: always pass it. Without it you get that machine's default output template, which can be anything. **[verified]** Template names live in that machine's After Effects preferences; a missing name is an error. **[unverified]**
- `-RStemplate "Best Settings"`, `-close DO_NOT_SAVE_CHANGES`, `-mem_usage <cache %> <total %>`, `-log <file>`, `-v ERRORS_AND_PROGRESS`: accepted, render completed. **[verified]** With `-log` the lines end in carriage returns, so prefer redirecting output as above.
- `-reuse`, `-continueOnMissingFootage`: listed in `-help`, not tried. **[unverified]**

What the output looks like **[verified]**:

```
aerender version 26.0x67
PROGRESS: Launching After Effects...
PROGRESS:  17/11/2026 2:46:45 pm GMT+11: Starting composition “Comp name”.
PROGRESS:  0:00:00:00 (1): 0 Seconds
PROGRESS:  0:00:00:01 (2): 0 Seconds
...
PROGRESS:  17/11/2026 2:46:46 pm GMT+11: Finished composition “Comp name”.
PROGRESS:  Total Time Elapsed: 2 Seconds
```

- One line per frame: timecode, frame count from 1, seconds for that frame. Some lines go missing; read the last one, do not count them.
- Success is the `Finished composition` line plus the output file existing.
- **The exit code is useless.** A wrong comp name printed `aerender ERROR: No comp was found with the given name.` and exited 0. Search the output for `aerender ERROR`.
- An existing output file is overwritten without warning. Give each render a new name.
- The `.aep` is not modified by rendering. A folder `<project>.aep Logs` appears next to it.
- After Effects 2027 was open while `aerender` 2025, 2026 and 2027 ran. Every render completed and the open app kept running. **[verified]**
- A project with 53 missing footage items still rendered a comp that did not use them. **[verified]**
- `aerender` renders what is on disk. Unsaved changes in the designer's open After Effects are not in the render, and their open project does not pick up your new version. Tell them which file you wrote. **[unverified]**

Optional check of a render, if `ffprobe` is installed **[verified]**:

```sh
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,nb_read_frames -of default=nw=1 "/path/to/work/project_v002.mp4"
```

## Looking inside the file format

`py_aep` installs three command-line tools, and its repository documents the `.aep` format chunk by chunk (`docs/file_format.md` at `github.com/forticheprod/py-aep`).

- `aep-visualize project.aep`: the project's structure as a tree (also Mermaid, Graphviz or JSON). **[verified]** on 0.20.0.
- `aep-compare a.aep b.aep`: byte-level differences per chunk (`--filter` narrows to one chunk type, `--context N` shows the bytes around each difference, `--json` for a script). Save a project, change one setting in After Effects, save again, compare: that is how an unknown field is found. **[verified]** that it runs on 0.20.0; the options are from its help text.
- `aep-validate project.aep reference.json`: checks what `py_aep` reads against values exported from After Effects by script. **[unverified]**

Run one without installing: `uvx --from py-aep==0.20.0 aep-visualize project.aep`. **[verified]**

### RIFX chunk notes discovered in production **[verified]**

- **Essential Graphics & Essential Properties:**
  - On a controller precomp (`LIST:Item`): `LIST:CIFO`, `LIST:CIF2`, `LIST:CIF3` define the Essential Graphics controllers and their UUIDs.
  - On an instance layer (`LIST:Layr` → `LIST:tdgp`): `tdmn` = `"ADBE Layer Overrides\0"`, followed by `LIST:OvG2` (`CprC` uint32 controller count + one `LIST:CPrp` → `Utf8` 36-byte UUID per controller) and `LIST:tdgp` containing the override property streams.
  - On a Media Replacement property (`tdmn` = `"ADBE Layer Source Alternate\0"`): `blsv` (4B version = `1`), `blsi` (4B big-endian `uint32` item ID of the replacement wrapper `CompItem` in `Media Replacement Comps`, or `0` for default), and `LIST:tdbs` (`cdat` is 4 zero bytes).
- **Folder item records (`LIST:Fold` and `LIST:Sfdr`) and file envelope:**
  - Inside `LIST:Fold` (after 14-byte `fdta`) and inside every folder's `LIST:Sfdr`, each `LIST:Item` chunk is immediately followed by 7 sibling folder-view chunks: `fvdv` (4B), `fiop` (1B), `ftts` (4B), `foac` (1B), `fiac` (1B), `fipc` (2B), `fifl` (4B). Grafting or filtering `LIST:Item` chunks inside `LIST:Sfdr` without keeping each item paired with its trailing `fvdv..fifl` tuple causes After Effects (verified on 26.5.4 and 27.0.1) to skip the modified folder sections with `"your project file is apparently damaged (skipped sections: N)"` and `"missing data in file"`.
  - After Effects appends an XMP metadata packet (`<?xpacket ...`) after `8 + rifx_size` at the end of the file, and text document chunks (`btdk`) begin with the bytes `LIST....btdk` whose body is opaque binary data rather than standard child RIFX chunks.
