# After Effects functions: what can be done by editing the .aep

Built by `tools/build_docs.py` from the area files; do not edit by hand.
The function list is the writable attributes and the methods of the After Effects scripting objects for the project, items, sources, layers, properties, keyframes, effects, masks, text, markers, import options and the render queue (After Effects Scripting Guide, `areas/_checklist.json`). The route is `py_aep` 0.20.0. Each row was proven on Windows: `py_aep` wrote the value into a new After Effects 2026 project, `aerender` 2026 (26.5.3) rendered that file, and the frames were measured with ffmpeg/ffprobe (work files are named in the proof cell, relative to the run folder).

Status words, as each area used them:
- render: a file written by the route was rendered by `aerender` (After Effects opened it) and the result was measured against a control render without the value. Values a picture does not show directly were read by After Effects itself: an expression on a probe layer turns the value into a pixel level.
- readback: After Effects opened a file written by the route and reported the value.
- unverified: `py_aep` can write it, but no run is recorded, or only a `py_aep` re-parse (none left).
- not possible: the value does not live in the .aep (application state, UI state, a runtime action), or After Effects itself must do it; the row says why.
- changes nothing: a method that only reads or acts at runtime and does not change the saved file.
- not done: needs a look in the After Effects UI (left for the user): `py_aep` writes it, `aerender` opened and rendered the file and `py_aep` re-reads the value, but nothing in a render or an expression shows it.

## Rows per status

| area | render | readback | unverified | not possible | changes nothing | not done | other |
|---|---|---|---|---|---|---|---|
| Project, items, sources, import options | 54 | 0 | 0 | 11 | 9 | 12 | 0 |
| Comps and layers | 61 | 0 | 0 | 13 | 11 | 13 | 0 |
| Properties, keyframes, expressions, effects by match name | 27 | 0 | 0 | 8 | 24 | 4 | 0 |
| Masks, text, markers | 50 | 0 | 0 | 2 | 6 | 7 | 0 |
| Render queue and output modules | 17 | 0 | 0 | 9 | 7 | 1 | 0 |

## Project, items, sources, import options

Source: `areas/a1_project_items.md`.

| function | object | py_aep route | status | proof |
|---|---|---|---|---|
| Project.bitsPerChannel | Project | `Project.bits_per_channel` (set) | render | aep-decode/proofs/ae2/a1/e2b.py, e2c.py: gray 0.4 through two Exposure adjustment layers (-12 then +12 stops) rendered 95 at 8 bits, 102 at 16 and 32 bits; gray 0.8 plus 0.8 in Add mode then -2 stops rendered 143 at 8 and 16 bits, 229 at 32 bits |
| Project.compensateForSceneReferredProfiles | Project | `Project.compensate_for_scene_referred_profiles` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e4_ui.aep: aerender rendered it and py_aep re-reads False; 12 renders (8, 16, 32 bits, linear blending or linearize on, working spaces ACEScg, ACES AP0, Rec.709 HLG, Rec.709 PQ, flag True vs False, e2e.py to e2g.py) gave identical pixels for True and False |
| Project.displayStartFrame | Project | `Project.display_start_frame` (set) | render | aep-decode/proofs/ae2/a1/e1.py (display settings read by timeToCurrentFormat(1.48, 25), rendered by aerender 2026): 1 gives frame text 00038 and sets frames_count_type to START_1 (they are the same stored field), 0 gives 00037; only 0 or 1 accepted) |
| Project.expressionEngine | Project | `Project.expression_engine` (set) | render | aep-decode/proofs/ae2/a1/e3.py: with javascript-1.0 the expressions using an arrow function, let, includes and padStart rendered 128, 77, 179, 128; with extendscript the same four fell back to the static 100 percent (255) and an ES3 expression stayed 153 in both |
| Project.feetFramesFilmType | Project | `Project.feet_frames_film_type` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e1_feet16.aep: aerender opened and rendered it, py_aep re-reads MM16 (2412) against MM35 (2413); timeToCurrentFormat(1.48, 25) gave 0002+05 for both, so no expression reads it |
| Project.footageTimecodeDisplayStartType | Project | `Project.footage_timecode_display_start_type` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e4_ui.aep: aerender opened and rendered it with FTCS_START_0, py_aep re-reads 2213; no expression reads it |
| Project.framesCountType | Project | `Project.frames_count_type` (set) | render | aep-decode/proofs/ae2/a1/e1.py (display settings read by timeToCurrentFormat(1.48, 25), rendered by aerender 2026): FC_START_0 gives frame text 00037, FC_START_1 gives 00038; aerender also shifts -s by one (frame 0 is outside the comp) |
| Project.framesUseFeetFrames | Project | `Project.frames_use_feet_frames` (set) | render | aep-decode/proofs/ae2/a1/e1.py (display settings read by timeToCurrentFormat(1.48, 25), rendered by aerender 2026): True gives the text 0002+05, False gives 00037) |
| Project.gpuAccelType | Project | `Project.gpu_accel_type` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e4_ui.aep: aerender opened and rendered it with SOFTWARE (1816), py_aep re-reads 1816; no expression reads it and the pixels are the same |
| Project.linearBlending | Project | `Project.linear_blending` (set) | render | aep-decode/proofs/ae2/a1/e2.py, e2d.py: white at 50 percent over gray 0.5 rendered 192 with linear_blending False and 204 with True |
| Project.linearizeWorkingSpace | Project | `Project.linearize_working_space` (set) | render | aep-decode/proofs/ae2/a1/e2d.py: gray 0.2 solid rendered 51 with False and 130 with True; colour (0.9, 0.3, 0.1) rendered 229,75,25 and 242,153,98 |
| Project.timeDisplayType | Project | `Project.time_display_type` (set) | render | aep-decode/proofs/ae2/a1/e1.py (display settings read by timeToCurrentFormat(1.48, 25), rendered by aerender 2026): TIMECODE gives the text 00:00:01:1x, FRAMES gives 00037) |
| Project.toolType | Project | none | not possible | the selected tool of the application window is UI state, not saved in the project |
| Project.transparencyGridThumbnails | Project | `Project.transparency_grid_thumbnails` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e4_ui.aep: aerender opened and rendered it with True, py_aep re-reads True; Project panel thumbnails only |
| Project.workingGamma | Project | `Project.working_gamma` (set) | render | aep-decode/proofs/ae2/a1/e2d.py, e2e.py: with linearize_working_space True and space None, gamma 2.4 rendered 190 and gamma 2.2 rendered 187 (py_aep accepts only 2.2 or 2.4) |
| Project.workingSpace | Project | `Project.working_space` (set) | render | aep-decode/proofs/ae2/a1/e2d.py, e2e.py: with linearize_working_space True the same probe (gray 0.4 through Exposure -6/+6) rendered 190 in space None, 187 in sRGB IEC61966-2.1, 173 in ProPhoto RGB; without linearize only 102 vs 98 (sRGB) vs 101 (ProPhoto) |
| Project.xmpPacket | Project | `Project.xmp_packet` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e4_ui.aep: aerender opened and rendered it with a dc:title packet, py_aep re-reads the xmpmeta element; File Info only |
| Project.autoFixExpressions | Project | `Project.auto_fix_expressions` (method) | render | aep-decode/proofs/ae2/a1/e11.py: layer expressions with thisComp.layer("Gone") and thisComp.layer('Gone') (no such layer) rendered the fallback 255; after auto_fix_expressions('Gone', 'Target') both rendered 102 = the 40 percent opacity of layer Target |
| Project.close | Project | none | not possible | app or dialog action; nothing in the .aep (dialogs, windows and the default import folder are application state) |
| Project.consolidateFootage | Project | `Project.consolidate_footage` (method) | render | aep-decode/proofs/ae2/a1/e12.py: 3 imports of one PNG (one renamed) plus a second PNG: footage items 5 before, 3 after (returns 2); the saved file re-reads 3, its four layers point at the kept items and After Effects rendered them (255 and 62,0,0 pixels) |
| Project.importFile | Project | `Project.import_file` (method) | render | after-effects.md:66,import_file + ImportOptions; PNG import rendered in AE 2026 and 2027 (aep-decode/AGENTS.md:PNG footage section) |
| Project.importFileWithDialog | Project | none | not possible | app or dialog action; nothing in the .aep (dialogs, windows and the default import folder are application state) |
| Project.importPlaceholder | Project | `Project.import_placeholder` (method) | render | aep-decode/proofs/ae2/a1/e7.py: a placeholder named PH (64x64, 2 s) read through source.width, duration and name.length gave 163, 51 and 51 in After Effects; a render that shows it stops with 'File Not Found PH' |
| Project.item | Project | `project.items` (read) | changes nothing | lookup by index; no file change |
| Project.itemByID | Project | `project.items[id]` (read) | changes nothing | lookup by id; no file change |
| Project.layerByID | Project | `Project.layer_by_id` (method) | changes nothing | lookup by id; no file change |
| Project.listColorProfiles | Project | `Project.list_color_profiles` (method) | changes nothing | reads the colour profile list; no file change |
| Project.reduceProject | Project | `Project.reduce_project` (method) | render | aep-decode/AGENTS.md:180,Verified edits. Caveat (verified 2026-12-22, AE 26.5.4): CompItem._source_ids_for_linking() omits `blsi` (`ADBE Layer Source Alternate`), so bare reduce_project deletes `Media Replacement Comps` wrapper comps and their footage; expand `items_to_keep` with `Property.alternate_source` targets first (aep-decode/AGENTS.md:Essential Properties section) |
| Project.removeUnusedFootage | Project | `Project.remove_unused_footage` (method) | render | aep-decode/AGENTS.md:179,Verified edits |
| Project.replaceFont | Project | `Project.replace_font` (method) | render | aep-decode/proofs/ae2/a1/e10.py: a text layer set to ArialMT read style.font.length 7 (35 percent, 88) in After Effects; after replace_font('ArialMT', 'CourierNewPSMT') it read 14 (70 percent, 179); returns True |
| Project.save | Project | `Project.save` (method) | render | after-effects.md:70; aep-decode/AGENTS.md:188,189 (every verified edit is saved by project.save and then rendered) |
| Project.saveWithDialog | Project | none | not possible | app or dialog action; nothing in the .aep (dialogs, windows and the default import folder are application state) |
| Project.setDefaultImportFolder | Project | none | not possible | app or dialog action; nothing in the .aep (dialogs, windows and the default import folder are application state) |
| Project.showWindow | Project | none | not possible | app or dialog action; nothing in the .aep (dialogs, windows and the default import folder are application state) |
| Item.comment | Item | `Item.comment` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e13.aep: aerender opened and rendered it and py_aep re-reads the comment 'hello' on a footage item and a comp; expressions source.comment and comp().comment error (fallback 255), so no expression reads it |
| Item.label | Item | `Item.label` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e13.aep: aerender opened and rendered it and py_aep re-reads label 1 (red) on a footage item and a comp; expressions source.label and comp().label error (fallback 255) |
| Item.name | Item | `Item.name` (set) | render | aep-decode/AGENTS.md:173,Verified edits: rename any item |
| Item.parentFolder | Item | `Item.parent_folder` (set) | render | aep-decode/AGENTS.md:176,Verified edits: move an item into a folder |
| Item.selected | Item | `Item.selected` (read only) | not possible | selection in the Project panel is UI state; py_aep reads it only |
| Item.addGuide | Item | `Item.add_guide` (method) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e13.aep: aerender opened and rendered it and py_aep re-reads Guide(horizontal, 10.0), Guide(vertical, 20.0), Guide(vertical, 30.0) on a comp and Guide(horizontal, 5.0) on a footage item; guides are not rendered and no expression reads them |
| Item.getGuideAsObject | Item | `item.guides` (read) | changes nothing | reads one guide; no file change |
| Item.remove | Item | `Item.remove` (method) | render | aep-decode/AGENTS.md:178,Verified edits: delete an item |
| Item.removeGuide | Item | `Item.remove_guide` (method) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e13b.py, e13_edit.aep: remove_guide(0) left two guides; aerender opened and rendered the saved file and py_aep re-reads them; guides are not rendered and no expression reads them |
| Item.setGuide | Item | `item.guides[i].position`, `.orientation_type` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e13b.py, e13_edit.aep: guide.position = 99.0 and guide.orientation_type = HORIZONTAL on an item's guides were saved, re-read (Guide(vertical, 99.0), Guide(horizontal, 30.0)) and rendered by aerender; guides are not rendered and no expression reads them |
| AVItem.duration | AVItem | `CompItem.duration` (set) | render | after-effects.md:69; aep-decode/AGENTS.md:184,copy.duration = 2.0 (comp only; a footage duration is read-only in the guide) |
| AVItem.frameDuration | AVItem | `CompItem.frame_duration` (set) | render | aep-decode/proofs/ae2/a1/e5.py: py_aep's CompItem.frame_duration is the length in frames (not seconds per frame): setting 75 on a 25 fps comp made thisComp.duration read 3.0 s (77 = 30 percent) against 2.0 s for 50; comp.frameDuration stayed 0.04 |
| AVItem.frameRate | AVItem | `CompItem.frame_rate` (set) | render | aep-decode/AGENTS.md:185,copy.frame_rate = 25 (comp only; a footage item's rate is its source's conform_frame_rate, after-effects.md:79) |
| AVItem.height | AVItem | `CompItem.height` (set) | render | aep-decode/proofs/ae2/a1/e5.py: comp height 150 read through comp().height gave 50 percent (128), 90 gave 30 percent (77); aerender rendered the 200x150 comp as a 200x150 video (e5_a_T1.mp4, ffprobe) |
| AVItem.name | AVItem | `AVItem.name` (set) | render | aep-decode/AGENTS.md:173,Verified edits: rename any item |
| AVItem.pixelAspect | AVItem | `CompItem.pixel_aspect`, `FootageItem.pixel_aspect` (set) | render | aep-decode/proofs/ae2/a1/e5.py: comp pixel_aspect 2.0 read through comp().pixelAspect gave 50 percent (128), 1.0 gave 25 percent (64), ffprobe shows sample aspect 2:1 on the render; FootageItem.pixel_aspect 2.0 read through source.pixelAspect gave 128, 1.0 gave 64 |
| AVItem.time | AVItem | `AVItem.time` (read only) | not possible | the current time of the item in the viewer is UI state; py_aep reads it only |
| AVItem.useProxy | AVItem | `AVItem.use_proxy` (set) | render | aep-decode/proofs/ae2/a1/e9.py: with -RStemplate 'Current Settings' an item with a proxy and use_proxy True rendered the proxy (74, green, 150); the same item with use_proxy set to False rendered the original (255); with 'Best Settings' (no proxies) every item rendered the original |
| AVItem.width | AVItem | `CompItem.width` (set) | render | aep-decode/proofs/ae2/a1/e5.py: comp width 200 read through comp().width gave 50 percent (128), 100 gave 25 percent (64); aerender rendered the comp as 200x150 (e5_a_T1.mp4, ffprobe) |
| AVItem.setProxy | AVItem | `AVItem.set_proxy` (method) | render | aep-decode/proofs/ae2/a1/e9.py: a 64x64 line PNG with set_proxy(seq_003.png, gray 75) rendered 74 with Current Settings, 255 with Best Settings |
| AVItem.setProxyToNone | AVItem | `AVItem.set_proxy_to_none` (method) | render | aep-decode/proofs/ae2/a1/e9.py: set_proxy then set_proxy_to_none rendered the original lines (255) under Current Settings; use_proxy re-reads False |
| AVItem.setProxyWithPlaceholder | AVItem | `AVItem.set_proxy_with_placeholder` (method) | render | aep-decode/proofs/ae2/a1/e9.py: a placeholder proxy named PXY made the Current Settings render stop with 'File Not Found PXY', so After Effects read the proxy py_aep wrote (a placeholder cannot be shown in a render) |
| AVItem.setProxyWithSequence | AVItem | `AVItem.set_proxy_with_sequence` (method) | render | aep-decode/proofs/ae2/a1/e9.py: set_proxy_with_sequence(seq_005.png) rendered gray 150 at frame 5 under Current Settings, the original (255) under Best Settings |
| AVItem.setProxyWithSolid | AVItem | `AVItem.set_proxy_with_solid` (method) | render | aep-decode/proofs/ae2/a1/e9.py: a green proxy solid rendered 0,254,0 under Current Settings, the original (255) under Best Settings |
| FootageItem.openInViewer | FootageItem | none | not possible | opens a window of the application; nothing in the .aep |
| FootageItem.replace | FootageItem | `FootageItem.replace` (method) | render | aep-decode/AGENTS.md:177,Verified edits: relink; after-effects.md:101 (.mov, .mp4, .wav, .aif, .jpg; PNG in aep-decode/AGENTS.md:PNG footage section) |
| FootageItem.replaceWithPlaceholder | FootageItem | `FootageItem.replace_with_placeholder` (method) | render | aep-decode/proofs/ae2/a1/e7.py: a PNG item replaced with a placeholder named PH2 (3 s) read source.duration 3.0 (77) and frameDuration 0.04 (102) in After Effects |
| FootageItem.replaceWithSequence | FootageItem | `FootageItem.replace_with_sequence` (method) | render | aep-decode/proofs/ae2/a1/e7.py: a PNG item replaced with seq_003.png became the sequence seq_[000-009].png; frame 5 of a 25 fps comp rendered gray 150 (frame 6 of the sequence at 30 fps) |
| FootageItem.replaceWithSolid | FootageItem | `FootageItem.replace_with_solid` (method) | render | aep-decode/proofs/ae2/a1/e7.py: a PNG item replaced with a green solid rendered 0,254,0 |
| FolderItem.item | FolderItem | `folder.compositions`, `footages`, `folders` (read) | changes nothing | lookup of a child; no file change |
| ItemCollection.addComp | ItemCollection | `FolderItem.add_comp` | render | after-effects.md:63,folder.add_comp(...) plus comp.add(item) |
| ItemCollection.addFolder | ItemCollection | `FolderItem.add_folder` | render | aep-decode/AGENTS.md:174,175,Verified edits: new folder |
| FootageSource.alphaMode | FootageSource | `FootageSource.alpha_mode` (set) | render | aep-decode/proofs/ae2/a1/e6.py: a PNG with red 128 at alpha 128 rendered red 62 as STRAIGHT, 127 as PREMULTIPLIED (matte black) and 127 as IGNORE |
| FootageSource.conformFrameRate | FootageSource | `FootageSource.conform_frame_rate` (set) | render | after-effects.md:79,Interpret footage: item.main_source.conform_frame_rate = 30 |
| FootageSource.fieldSeparationType | FootageSource | `FootageSource.field_separation_type` (set) | render | aep-decode/proofs/ae2/a1/e6c.py: a PNG of alternating white and black lines rendered white, black, white on three neighbouring rows with OFF, all white with UPPER_FIELD_FIRST and all black with LOWER_FIELD_FIRST |
| FootageSource.highQualityFieldSeparation | FootageSource | `FootageSource.high_quality_field_separation` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a1/e6e.py, e6f.py: aerender rendered the files and py_aep re-reads the flag, but UPPER_FIELD_FIRST with the flag False and True gave identical pixels on a noise PNG and on progressive video (mean difference 0.0); the setting only matters for interlaced footage, which no tool here can make |
| FootageSource.invertAlpha | FootageSource | `FootageSource.invert_alpha` (set) | render | aep-decode/proofs/ae2/a1/e6.py: a PNG with an opaque left half and a transparent right half rendered white left, black right; with invert_alpha True it rendered black left, white right |
| FootageSource.loop | FootageSource | `FootageSource.loop` (set) | render | aep-decode/proofs/ae2/a1/e6d.py: a 3 s clip read through source.duration gave 3.0 s with loop 1 and 9.0 s with loop 3 |
| FootageSource.premulColor | FootageSource | `FootageSource.premul_color` (set) | render | aep-decode/proofs/ae2/a1/e6.py: the same PNG as PREMULTIPLIED rendered red 127 with matte black and 0 with matte white |
| FootageSource.removePulldown | FootageSource | `FootageSource.remove_pulldown` (set) | render | aep-decode/proofs/ae2/a1/e6d.py: a 5 s 25 fps clip with remove_pulldown WSSWW read 4.0 s duration and a frame duration of at least 0.05 s through expressions (py_aep still re-reads 5.0 s and 20 fps); a control without it read 5.0 s and 0.04 s |
| FootageSource.guessAlphaMode | FootageSource | none | not possible | AE inspects the footage file and sets the value; py_aep cannot analyse a media file the way AE does |
| FootageSource.guessPulldown | FootageSource | none | not possible | AE inspects the footage file and sets the value; py_aep cannot analyse a media file the way AE does |
| FileSource.reload | FileSource | none | changes nothing | re-reads the file at runtime; no file change |
| SolidSource.color | SolidSource | `SolidSource.color` (set) | render | aep-decode/proofs/ae2/a1/e7.py: a solid made red by replace_with_solid, then main_source.color set to blue, rendered 0,0,254 |
| ImportOptions.file | ImportOptions | `ImportOptions.file` (set) | render | after-effects.md:66,ImportOptions(path) |
| ImportOptions.forceAlphabetical | ImportOptions | `ImportOptions.force_alphabetical` (set) | render | aep-decode/proofs/ae2/a1/e8.py: ab_a.png, ab_b.png, ab_c.png with sequence and force_alphabetical True imported as a 3-frame sequence (frame 1 rendered 100 = ab_b, duration 0.1 s); with False py_aep refuses it as not numbered |
| ImportOptions.importAs | ImportOptions | `ImportOptions.import_as` (set) | render | after-effects.md:78,80,ImportAsType.COMP, COMP_CROPPED_LAYERS |
| ImportOptions.rangeEnd | ImportOptions | `ImportOptions.range_end` (set) | render | aep-decode/proofs/ae2/a1/e8.py: range 3 to 6 imported seq_[003-006].png, 4 frames, duration 0.133 s read in After Effects |
| ImportOptions.rangeStart | ImportOptions | `ImportOptions.range_start` (set) | render | aep-decode/proofs/ae2/a1/e8.py: range 3 to 6 imported seq_[003-006].png; frame 1 rendered gray 100 (= seq_004), duration 0.133 s read in After Effects |
| ImportOptions.sequence | ImportOptions | `ImportOptions.sequence` (set) | render | aep-decode/proofs/ae2/a1/e8.py: seq_003.png with sequence True imported seq_[000-009].png (10 frames, frame 1 rendered 24), with False imported the single frame (rendered 74, duration 0) |
| ImportOptions.canImportAs | ImportOptions | `ImportOptions.can_import_as` (method) | changes nothing | query; no file change |
| ImportOptions.isFileNameNumbered | ImportOptions | `ImportOptions.is_file_name_numbered` (method) | changes nothing | query; no file change |

### Not done

Need a look in the After Effects UI (left for the user); aerender opened and rendered each file and py_aep re-reads the value, but no render and no expression shows it:

- `Project.compensateForSceneReferredProfiles`
- `Project.feetFramesFilmType`
- `Project.footageTimecodeDisplayStartType`
- `Project.gpuAccelType`
- `Project.transparencyGridThumbnails`
- `Project.xmpPacket`
- `Item.comment`
- `Item.label`
- `Item.addGuide`
- `Item.removeGuide`
- `Item.setGuide`
- `FootageSource.highQualityFieldSeparation`

## Comps and layers

Source: `areas/a2_comps_layers.md`.

| function | object | py_aep route | status | proof |
|---|---|---|---|---|
| CompItem.bgColor | CompItem | `CompItem.bg_color` (set) | render | a2/grid1.aep, cells pr_bgR / pr_bgB: expression `comp().bgColor` read back the written [0.2, 0.4, 0.6]: R gray 51 (20 %), B gray 153 (60 %) |
| CompItem.counters | CompItem | none | not possible: py_aep 0.20.0 has no way to write counters (tried hasattr on CompItem and a search of the py_aep source: nothing) | no py_aep attribute |
| CompItem.displayStartFrame | CompItem | `CompItem.display_start_frame` (set) | render | a2/grid1.aep, cell pr_dsf: display_start_frame = 50 at 25 fps, expression displayStartTime*10 rendered gray 51 (2.0 s = 20 %) |
| CompItem.displayStartTime | CompItem | `CompItem.display_start_time` (set) | render | a2/grid1.aep, cell pr_dst: display_start_time = 3.0, expression displayStartTime*10 rendered gray 77 (30 %) |
| CompItem.draft3d | CompItem | `CompItem.draft3d` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep: aerender opened and rendered it; draft3d re-reads True. Three shadow cells: shadow pixel 0 with draft3d False and True alike (194 with the light's shadow off), so the final render ignores it. Expressions cannot read it (a2/batt.aep) |
| CompItem.dropFrame | CompItem | `CompItem.drop_frame` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; drop_frame re-reads True. No expression or render effect (a2/batt.aep) |
| CompItem.frameBlending | CompItem | `CompItem.frame_blending` (set) | render | after-effects.md:100,wrapper comp frame_blending = True |
| CompItem.frameDuration | CompItem | `CompItem.frame_rate` (set); py_aep's `CompItem.frame_duration` is the length in frames, not seconds per frame | render | a2/p5.aep: `frame_rate = 10`, expression frameDuration*500 rendered gray 128 (0.1 s). py_aep's `frame_duration` is the comp length in FRAMES (frame_duration = 10 made duration 0.4 s, gray 102; frameDuration stayed 0.04 s, gray 51) |
| CompItem.hideShyLayers | CompItem | `CompItem.hide_shy_layers` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; hide_shy_layers re-reads True. No expression or render effect (a2/batt.aep) |
| CompItem.motionBlur | CompItem | `CompItem.motion_blur` (set) | render | a2/grid2.aep rendered with -RStemplate "Current Settings": comp switch off gave a sharp bar (255 at x 15,16), on gave a blur (26..47 over x 9..21). With "Best Settings" (a2/grid1.aep, cell mbv_off) the switch is ignored: blurred either way |
| CompItem.motionBlurAdaptiveSampleLimit | CompItem | `CompItem.motion_blur_adaptive_sample_limit` (set) | render | a2/grid1.aep: samples 2 with limit 2 gave two separate bars (cell mbv_s2); samples 2 with limit 128 gave the same smooth blur as 16 samples (mbv_s2l128: 26..47 over x 9..21) |
| CompItem.motionBlurSamplesPerFrame | CompItem | `CompItem.motion_blur_samples_per_frame` (set) | render | a2/grid1.aep: samples 2 and limit 2 gave two ghost bars (128 at x 9,10 and 15,16, 0 between); 16 samples gave a smooth blur (cell mbv_a360) |
| CompItem.motionGraphicsTemplateName | CompItem | `CompItem.motion_graphics_template_name` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/p5.aep: aerender opened and rendered comp MG; motion_graphics_template_name re-reads 'A2 TPL' after save and parse. No expression or render effect |
| CompItem.preserveNestedFrameRate | CompItem | `CompItem.preserve_nested_frame_rate` (set) | render | a2/grid1.aep, cells pfrT / pfrC: inner comp at 5 fps, opacity expression min(100, time*500), outer 25 fps frame 1: preserved gray 0 (inner time snapped to 0), not preserved gray 51 |
| CompItem.preserveNestedResolution | CompItem | `CompItem.preserve_nested_resolution` (set) | render | a2/p4.aep, comp PNRP2 rendered with "Current Settings": inner comp with its own Half resolution and a solid edge at x 17: preserved gave the edge at x 18 (half-res grid), not preserved at x 17 |
| CompItem.renderer | CompItem | `CompItem.renderer` (set) | render | a2/p3.aep, comps RND0..3 (3D shadow scene): 'ADBE Calder' pixel (18,18) = 140 against 0 for 'ADBE Advanced 3d'; 'ADBE Ernst' aerender error "Cinema 4D: Render Failed"; 'ADBE Picasso' identical to Advanced 3d |
| CompItem.resolutionFactor | CompItem | `CompItem.resolution_factor` (set) | render | a2/p3.aep, rendered with "Current Settings": resolution_factor [2, 2] on a 64x64 comp gave a 32x32 file (RES), factor [1, 1] gave 64x64 (RES0); "Best Settings" ignores it (64x64) |
| CompItem.shutterAngle | CompItem | `CompItem.shutter_angle` (set) | render | a2/grid1.aep: cell pr_sa angle 90, expression shutterAngle/2 rendered gray 115 (45 %), default 180 gray 231 (pr_sa0); blur width 7 px at 180 against 12 px at 360 (cells mbv_a180, mbv_a360) |
| CompItem.shutterPhase | CompItem | `CompItem.shutter_phase` (set) | render | a2/grid1.aep: cell pr_sp phase -45, expression (shutterPhase+90)/2 rendered gray 57, default 0 gray 115 (pr_sp0); phase 0 moved the blur window 3 px right (cell mbv_ph0) |
| CompItem.workAreaDuration | CompItem | `CompItem.work_area_duration` (set) | render | a2/p3.aep, comp WA (25 frames): work_area_start 0.2, work_area_duration 0.4; aerender without -s/-e wrote 10 frames, last frame gray 143 (t = 0.56 s, expression time*100), Best and Current Settings alike |
| CompItem.workAreaStart | CompItem | `CompItem.work_area_start` (set) | render | a2/p3.aep, comp WA: work_area_start 0.2; aerender without -s/-e wrote 10 frames starting at gray 51 (t = 0.2 s, expression time*100) |
| CompItem.duplicate | CompItem | `CompItem.duplicate` (method) | render | aep-decode/AGENTS.md:183,Verified edits: comp.duplicate(); after-effects.md:92 |
| CompItem.exportAsMotionGraphicsTemplate | CompItem | none | not possible | writes a separate .mogrt file with AE's own packager; py_aep has no route |
| CompItem.getMotionGraphicsTemplateControllerName | CompItem | `CompItem.motion_graphics_template_controller_names` (read) | changes nothing | reads a name; no file change |
| CompItem.setMotionGraphicsControllerName | CompItem | `EssentialGraphicsController.name` (set), from `CompItem.motion_graphics_controllers` | not done: needs a look in the After Effects UI (left for the user) | a2/p5b.aep: renamed through the controller (comp.motion_graphics_controllers[0].name = ...); re-reads 'renamed' after save and parse; aerender opened and rendered comp MG of that file. No expression or render effect |
| CompItem.layer | CompItem | `comp.layers[i]` (read) | changes nothing | lookup; no file change |
| CompItem.openInEssentialGraphics | CompItem | none | not possible | opens a window of the application; nothing in the .aep |
| CompItem.openInViewer | CompItem | none | not possible | opens a window of the application; nothing in the .aep |
| Layer.autoOrient | Layer | `Layer.auto_orient` (set) | render | a2/grid1.aep, cells aoT / aoC: ALONG_PATH on a diagonal path turned a 10x2 bar: pixel (8,8) 255 against 0 without |
| Layer.comment | Layer | `Layer.comment` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; comment 'A2 comment' re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep) |
| Layer.inPoint | Layer | `Layer.in_point` (set) | render | after-effects.md:61,Timing: start_time, in_point, out_point; aep-decode/AGENTS.md:189 |
| Layer.label | Layer | `Layer.label` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; label 9 re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep) |
| Layer.locked | Layer | `Layer.locked` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; locked True re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep) |
| Layer.outPoint | Layer | `Layer.out_point` (set) | render | after-effects.md:61,Timing: start_time, in_point, out_point; aep-decode/AGENTS.md:189 |
| Layer.parent | Layer | `Layer.parent` (set) | render | after-effects.md:76,Parenting: child.parent = p |
| Layer.shy | Layer | `Layer.shy` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; shy True re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep) |
| Layer.solo | Layer | `Layer.solo` (set) | render | a2/grid1.aep, cells soloT / soloC: soloed white layer under a grey one rendered 255, without solo 77 |
| Layer.startTime | Layer | `Layer.start_time` (set) | render | after-effects.md:61,Timing: start_time, in_point, out_point; aep-decode/AGENTS.md:189 |
| Layer.stretch | Layer | `Layer.stretch` (set) | render | after-effects.md:115; aep-decode/AGENTS.md:289,Gotchas, verified by render |
| Layer.activeAtTime | Layer | `Layer.active_at_time` (method) | changes nothing | reads a flag at a time; no file change |
| Layer.addGuide | Layer | none | not possible: py_aep 0.20.0 has no way to write a layer guide (tried hasattr add_guide, remove_guide, set_guide on a layer: False) | only CompItem has add_guide and remove_guide in py_aep |
| Layer.applyPreset | Layer | none | not possible | an .ffx preset is applied by AE's own code; py_aep has no preset reader. Replay the preset's effects by match name instead (after-effects.md:59) |
| Layer.copyToComp | Layer | `Layer.copy_to_comp` (method) | render | after-effects.md:63; aep-decode/AGENTS.md:284 |
| Layer.doSceneEditDetection | Layer | none | not possible | AE analyses the footage frames and splits the layer; py_aep cannot analyse media |
| Layer.duplicate | Layer | `Layer.duplicate` (method) | render | aep-decode/AGENTS.md:188,Verified edits: layer.duplicate(); after-effects.md:63 |
| Layer.getGuideAsObject | Layer | none | changes nothing | reads a guide; no file change |
| Layer.moveAfter | Layer | `Layer.move_after` (method) | render | a2/grid1.aep, cells maT / maC: layer C moved after B: top pixel 77 (B) against 153 (C) without |
| Layer.moveBefore | Layer | `Layer.move_before` (method) | render | after-effects.md:66,layer.move_before(other) |
| Layer.moveToBeginning | Layer | `Layer.move_to_beginning` (method) | render | a2/grid1.aep, cells mbT / mbC: bottom white layer moved to the top: 255 against 77 |
| Layer.moveToEnd | Layer | `Layer.move_to_end` (method) | render | aep-decode/AGENTS.md:191,solid.move_to_end() |
| Layer.remove | Layer | `Layer.remove` (method) | render | aep-decode/AGENTS.md:193,comp.layers[0].remove(); after-effects.md:65 |
| Layer.removeGuide | Layer | none | not possible: py_aep 0.20.0 has no way to write a layer guide (tried hasattr add_guide, remove_guide, set_guide on a layer: False) | only CompItem has add_guide and remove_guide in py_aep |
| Layer.setGuide | Layer | none | not possible: py_aep 0.20.0 has no way to write a layer guide (tried hasattr add_guide, remove_guide, set_guide on a layer: False) | only CompItem has add_guide and remove_guide in py_aep |
| Layer.setParentWithJump | Layer | `Layer.set_parent_with_jump` (method) | render | a2/grid1.aep, cells pjT / pjC: child at (8,8) under a parent at (4,4): jump drew it at (12,12) (255, and 0 at (8,8)); `parent =` kept it at (8,8) |
| AVLayer.adjustmentLayer | AVLayer | `AVLayer.adjustment_layer` (set) | render | a2/grid1.aep, cells adjT / adjC: Invert on an adjustment layer over white: centre 0; as a normal grey layer: 127 |
| AVLayer.audioEnabled | AVLayer | `AVLayer.audio_enabled` (set) | render | after-effects.md:65,switching layers and audio on or off |
| AVLayer.blendingMode | AVLayer | `AVLayer.blending_mode` (set) | render | a2/grid1.aep, cells blendT / blendC: grey 0.5 over grey 0.5 with MULTIPLY: 64; NORMAL: 128 |
| AVLayer.collapseTransformation | AVLayer | `AVLayer.collapse_transformation` (set) | render | a2/grid1.aep, cells colT / colC (4x4 precomp at 800 %): collapsed stays 255 to the right edge (x 31); not collapsed fades 239, 207, 175, 143 at x 28..31, and the left ramp differs (16..255 against 72..255) |
| AVLayer.effectsActive | AVLayer | `AVLayer.effects_active` (set) | render | a2/grid1.aep, cells fxT / fxC: Invert on white with effects_active False: 255; True: 0 |
| AVLayer.environmentLayer | AVLayer | `AVLayer.environment_layer` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; environment_layer re-reads True. No expression or render effect found |
| AVLayer.frameBlendingType | AVLayer | `AVLayer.frame_blending_type` (set) | render | after-effects.md:100,inner layer's frame_blending_type |
| AVLayer.guideLayer | AVLayer | `AVLayer.guide_layer` (set) | render | after-effects.md:83,Layer switches: guide_layer, three_d_layer (under Works, tested by rendering) |
| AVLayer.motionBlur | AVLayer | `AVLayer.motion_blur` (set) | render | a2/grid1.aep, cell mbv_lyroff: layer switch off gave a sharp bar (255 at x 15,16); on gave a blur (mbv_a360: 26..47 over x 9..21) |
| AVLayer.preserveTransparency | AVLayer | `AVLayer.preserve_transparency` (set) | render | a2/grid1.aep, cells ptT / ptC: white layer over a half-frame layer: right half 0 with the switch, 255 without |
| AVLayer.quality | AVLayer | `AVLayer.quality` (set) | render | a2/grid2.aep rendered with "Current Settings": rotated solid, wireframe 97 bright pixels against 256; draft 0 anti-aliased levels against 18 at best |
| AVLayer.samplingQuality | AVLayer | `AVLayer.sampling_quality` (set) | render | a2/grid1.aep, cells sqT / sqC (4x4 precomp at 800 %): bicubic edge 109, 75, 42, 13 against bilinear 112, 80, 48, 16 (steps 34, 33, 29 against a straight 32); a small but systematic difference |
| AVLayer.threeDLayer | AVLayer | `AVLayer.three_d_layer` (set) | render | after-effects.md:83,Layer switches: guide_layer, three_d_layer (under Works, tested by rendering) |
| AVLayer.threeDPerChar | AVLayer | `AVLayer.three_d_per_char` (set) | not done: needs a look in the After Effects UI (left for the user) | a2/grid2.aep: aerender opened and rendered it; three_d_per_char re-reads True. Cells t3dT / t3dC (text rotated 60 degrees about Y) have the same bounding box (3..23, 14..19): no render effect without a text animator |
| AVLayer.timeRemapEnabled | AVLayer | `AVLayer.time_remap_enabled` (set) | render | a2/grid1.aep, cells trT / trC: remap keys held at 0.8 s, inner opacity expression time*100: 204 (80 %); no remap at frame 1: 10 |
| AVLayer.trackMatteType | AVLayer | `AVLayer.track_matte_type` (set) | render | after-effects.md:77,layer.set_track_matte(matte, TrackMatteType.LUMA/ALPHA) |
| AVLayer.addToMotionGraphicsTemplate | AVLayer | `AVLayer.add_to_motion_graphics_template` (method) | not done: needs a look in the After Effects UI (left for the user) | a2/p5.aep: can_add True for footage and precomp layers, False for text; the layer was added (controller 'still_1080.png'), re-read after save and parse; aerender opened and rendered comp MG. No render effect |
| AVLayer.addToMotionGraphicsTemplateAs | AVLayer | `AVLayer.add_to_motion_graphics_template_as` (method) | not done: needs a look in the After Effects UI (left for the user) | a2/p5.aep: added a precomp layer as 'ctl name'; the controller name re-reads after save and parse; aerender opened and rendered comp MG. No render effect |
| AVLayer.audioActiveAtTime | AVLayer | `AVLayer.audio_active_at_time` (method) | changes nothing | query; no file change |
| AVLayer.calculateTransformFromPoints | AVLayer | `AVLayer.calculate_transform_from_points` (method) | changes nothing: computes a transform from three points and leaves the layer as it was; py_aep returns it as a dict | a2: 40x20 solid at (50,50), scale 200 %: calculate_transform_from_points([10,30,0],[90,30,0],[10,70,0]) gave position [10,30,0], scale [200,200,100], anchor [0,0,0]; transform unchanged afterwards |
| AVLayer.canAddToMotionGraphicsTemplate | AVLayer | `AVLayer.can_add_to_motion_graphics_template` (method) | changes nothing | query; no file change |
| AVLayer.compPointToSource | AVLayer | `AVLayer.comp_point_to_source` (method) | changes nothing: computes a point at run time; no file change | a2: 40x20 solid at (50,50), scale 200 %: comp_point_to_source([10,30]) gave [0,0], as worked by hand |
| AVLayer.openInViewer | AVLayer | none | not possible | opens a window of the application; nothing in the .aep |
| AVLayer.removeTrackMatte | AVLayer | `AVLayer.remove_track_matte` (method) | render | a2/grid1.aep, cells tmT / tmC: ALPHA matte on the left half, then removed: right half 255; kept: 0 |
| AVLayer.replaceSource | AVLayer | `AVLayer.replace_source` (method) | render | after-effects.md:63; after-effects.md:99,replace_source(comp), 92 layers rendered |
| AVLayer.setTrackMatte | AVLayer | `AVLayer.set_track_matte` (method) | render | after-effects.md:77,layer.set_track_matte(matte, TrackMatteType.LUMA/ALPHA) |
| AVLayer.sourcePointToComp | AVLayer | `AVLayer.source_point_to_comp` (method) | changes nothing: computes a point at run time; no file change | a2: same solid: source_point_to_comp([0,0]) gave [10,30], as worked by hand |
| AVLayer.sourceRectAtTime | AVLayer | `layer.source_rect_at_time` (read) | changes nothing | computes a rectangle; no file change (AE:64 uses it inside an expression that AE evaluates) |
| TextLayer.addAllMaterialOverrides | TextLayer | none | not possible: py_aep 0.20.0 has no way to write material overrides (tried hasattr add_all_material_overrides: False; no such name in its source) | no py_aep attribute |
| ShapeLayer.addAllMaterialOverrides | ShapeLayer | none | not possible: py_aep 0.20.0 has no way to write material overrides (tried hasattr add_all_material_overrides: False; no such name in its source) | no py_aep attribute |
| LightLayer.lightType | LightLayer | `LightLayer.light_type` (set) | render | a2/grid1.aep, cells lt_*: AMBIENT at 50 % flat 128; PARALLEL uniform 243..255; SPOT centre 90, corner 247..0; POINT gradient 247..116; no light 255 |
| LayerCollection.add | LayerCollection | `CompItem.add` | render | after-effects.md:66,comp.add(item) |
| LayerCollection.addBoxText | LayerCollection | `CompItem.add_box_text` | render | aep-decode/AGENTS.md:277,add_box_text with box_text_pos, verified in AE 2027 |
| LayerCollection.addCamera | LayerCollection | `CompItem.add_camera` | render | a2/grid1.aep, cells camT / camC: camera at z -64 with zoom 32 drew a 16 px layer 8 px wide; without a camera 16 px |
| LayerCollection.addLight | LayerCollection | `CompItem.add_light` | render | a2/grid1.aep, cells lt_*: layer lit by the light 128 / 255 / 90 / 200 against 255 unlit |
| LayerCollection.addNull | LayerCollection | `CompItem.add_null` | render | aep-decode/AGENTS.md:192,comp.add_null() |
| LayerCollection.addShape | LayerCollection | `CompItem.add_shape` | render | after-effects.md:64,comp.add_shape() |
| LayerCollection.addSolid | LayerCollection | `CompItem.add_solid` | render | aep-decode/AGENTS.md:190,comp.add_solid(...) |
| LayerCollection.addText | LayerCollection | `CompItem.add_text` | render | aep-decode/AGENTS.md:203,comp.add_text("Hello") |
| LayerCollection.addVerticalBoxText | LayerCollection | `CompItem.add_vertical_box_text` | render | a2/grid1.aep, cells btxV / btxH: 'HHHH' in a 28x28 box: vertical box text bounding box x 15..28, y 3..24; horizontal x 2..22, y 2..7 |
| LayerCollection.addVerticalText | LayerCollection | `CompItem.add_vertical_text` | render | a2/grid1.aep, cells txtV / txtH: 'HHHH' at 8 px: vertical text 4 px wide, 14 tall; horizontal 15 wide, 6 tall |
| LayerCollection.addParametricMesh | LayerCollection | `CompItem.add_parametric_mesh` | not possible: the layer py_aep 0.20.0 writes does not render in After Effects 2026 (tried CUBE and SPHERE, classic and 'ADBE Calder' renderer) | a2/p3.aep comp MESH and a2/p4.aep comps M_sph, M_cube_calder: aerender error "internal verification failure, sorry! {invalid index in indexed group}", no output file |
| LayerCollection.byName | LayerCollection | `comp.layers` filtered by name (read) | changes nothing | lookup; no file change |
| LayerCollection.precompose | LayerCollection | `CompItem.precompose` | render | after-effects.md:63,precompose(indices, name) |

### Not done

- `CompItem.draft3d`: a2/grid2.aep: aerender opened and rendered it; draft3d re-reads True. Three shadow cells: shadow pixel 0 with draft3d False and True alike (194 with the light's shadow off), so the final render ignores it. Expressions cannot read it (a2/batt.aep)
- `CompItem.dropFrame`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; drop_frame re-reads True. No expression or render effect (a2/batt.aep)
- `CompItem.hideShyLayers`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; hide_shy_layers re-reads True. No expression or render effect (a2/batt.aep)
- `CompItem.motionGraphicsTemplateName`: a2/p5.aep: aerender opened and rendered comp MG; motion_graphics_template_name re-reads 'A2 TPL' after save and parse. No expression or render effect
- `CompItem.setMotionGraphicsControllerName`: a2/p5b.aep: renamed through the controller (comp.motion_graphics_controllers[0].name = ...); re-reads 'renamed' after save and parse; aerender opened and rendered comp MG of that file. No expression or render effect
- `Layer.comment`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; comment 'A2 comment' re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep)
- `Layer.label`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; label 9 re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep)
- `Layer.locked`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; locked True re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep)
- `Layer.shy`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; shy True re-reads after save and parse. An expression cannot read it and it does not change a frame (a2/batt.aep)
- `AVLayer.environmentLayer`: a2/grid2.aep, comp UIVALS: aerender opened and rendered the file; environment_layer re-reads True. No expression or render effect found
- `AVLayer.threeDPerChar`: a2/grid2.aep: aerender opened and rendered it; three_d_per_char re-reads True. Cells t3dT / t3dC (text rotated 60 degrees about Y) have the same bounding box (3..23, 14..19): no render effect without a text animator
- `AVLayer.addToMotionGraphicsTemplate`: a2/p5.aep: can_add True for footage and precomp layers, False for text; the layer was added (controller 'still_1080.png'), re-read after save and parse; aerender opened and rendered comp MG. No render effect
- `AVLayer.addToMotionGraphicsTemplateAs`: a2/p5.aep: added a precomp layer as 'ctl name'; the controller name re-reads after save and parse; aerender opened and rendered comp MG. No render effect

## Properties, keyframes, expressions, effects by match name

Source: `areas/a3_properties_keyframes.md`.

| function | object | py_aep route | status | proof |
|---|---|---|---|---|
| PropertyBase.enabled | PropertyBase | `PropertyBase.enabled` (set) | render | after-effects.md:65,switching layers ... on or off; after-effects.md:88,layer style enabled flag, rendered |
| PropertyBase.name | PropertyBase | `PropertyBase.name` (set) | render | aep-decode/AGENTS.md:188,dup.name = "copy"; aep-decode/AGENTS.md:183,copy.name |
| PropertyBase.propertyType | PropertyBase | `PropertyBase.property_type` (read only) | not possible | fixed by what the property is (property, group, layer), not a setting; py_aep reads it |
| PropertyBase.selected | PropertyBase | `PropertyBase.selected` (read only) | not possible | selection is UI state; py_aep reads it only |
| PropertyBase.duplicate | PropertyBase | `PropertyBase.duplicate` (method) | render | aep-decode/proofs/ae2/a3/t1.aep (build_a3.py, probes 0-2): Invert effect duplicated and renamed Dup2; an expression read effect(2).name.length*10 and rendered 40 (control layer with one effect: error sentinel 100); effect(1) 60 |
| PropertyBase.moveTo | PropertyBase | `PropertyBase.move_to` (method) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 3-5): Tint named BBBBBB moved to index 0; expression effect(1).name.length*10 rendered 60, effect(2) 30; control layer without the move rendered 30 for effect(1) |
| PropertyBase.propertyGroup | PropertyBase | `prop.parent_property` (read) | changes nothing | returns an ancestor group; no file change |
| PropertyBase.remove | PropertyBase | `PropertyBase.remove` (method) | render | aep-decode/AGENTS.md:209,Verified edits: effects removed; after-effects.md:65 |
| PropertyGroup.addProperty | PropertyGroup | `PropertyGroup.add_property` (method) | render | aep-decode/AGENTS.md:211,effects.add_property(match name); after-effects.md:59,64,effects, shape groups |
| PropertyGroup.canAddProperty | PropertyGroup | `PropertyGroup.can_add_property` (method) | changes nothing | query; no file change (aep-decode/AGENTS.md:210 calls it before add_property) |
| PropertyGroup.addVariableFontAxis | PropertyGroup | `PropertyGroup.add_variable_font_axis` (method) | render | aep-decode/proofs/ae2/a3/vf1.aep: Bahnschrift wght axis added to a text animator, value 300 / default (none) / 700; aerender white-pixel sum of 'HHH' was 1366 / 1862 / 2422, so After Effects read the axis. Needs fontTools and the font file (font_file argument) |
| PropertyGroup.property | PropertyGroup | `group[match_name]` or `group.property(...)` (read) | changes nothing | lookup by name or index; no file change |
| Property.dimensionsSeparated | Property | `Property.dimensions_separated` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 6-11): flag set, X and Y follower values 40 and 70; expressions xPosition 40, yPosition 70, position[0] 40; flag only gave xPosition 30; unseparated control xPosition gave the error sentinel 100 |
| Property.essentialPropertySource | Property | `Property.essential_property_source` (read only) | not possible: py_aep 0.20.0 has no way to write essential_property_source (tried: assigning it raises AttributeError, property has no setter; it reads None on a property that is not an essential property) | aep-decode/proofs/ae2/a3/explore.py |
| Property.expression | Property | `Property.expression` (set) | render | after-effects.md:64,Writing .expression works; after-effects.md:84 |
| Property.expressionEnabled | Property | `Property.expression_enabled` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 12-13): static 20 with expression 55; enabled False rendered 20, enabled True rendered 55 |
| Property.propertyValueType | Property | `Property.property_value_type` (read only) | not possible | fixed by the property's definition (number, colour, shape ...), not a setting; py_aep reads it |
| Property.addKey | Property | `Property.add_key` (method) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 14-18): add_key(1.0) then add_key(3.0) on Opacity; numKeys 2, key(1).time 1.0, valueAtTime(2) 50 |
| Property.addToMotionGraphicsTemplate | Property | `Property.add_to_motion_graphics_template` (method) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a3/t4.aep: aerender opened and rendered it; py_aep re-reads comp.motion_graphics_template_controller_names ['Opacity'] after save and parse; Position returns False from can_add; no expression reads the Essential Graphics panel and no render changes |
| Property.addToMotionGraphicsTemplateAs | Property | `Property.add_to_motion_graphics_template_as` (method) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a3/t5.aep: aerender opened and rendered it; py_aep re-reads controller names ['MyOp'] after save and parse; no expression reads the Essential Graphics panel and no render changes |
| Property.canAddToMotionGraphicsTemplate | Property | `Property.can_add_to_motion_graphics_template` (method) | changes nothing | read or query; no file change |
| Property.getInputStageCycleSafeLimit | Property | none | changes nothing | reads a limit; no file change |
| Property.getSeparationFollower | Property | `Property.get_separation_follower` (method) | changes nothing | read; no file change |
| Property.isInterpolationTypeValid | Property | `Property.is_interpolation_type_valid` (method) | changes nothing | read or query; no file change |
| Property.keyInInterpolationType | Property | `prop.keyframes[i].in_interpolation_type` (read) | changes nothing | read; no file change |
| Property.keyInSpatialTangent | Property | `prop.keyframes[i].in_spatial_tangent` (read) | changes nothing | read; no file change |
| Property.keyInTemporalEase | Property | `prop.keyframes[i].in_temporal_ease` (read) | changes nothing | read; no file change |
| Property.keyLabel | Property | `prop.keyframes[i].label` (read) | changes nothing | read; no file change |
| Property.keyOutInterpolationType | Property | `prop.keyframes[i].out_interpolation_type` (read) | changes nothing | read; no file change |
| Property.keyOutSpatialTangent | Property | `prop.keyframes[i].out_spatial_tangent` (read) | changes nothing | read; no file change |
| Property.keyOutTemporalEase | Property | `prop.keyframes[i].out_temporal_ease` (read) | changes nothing | read; no file change |
| Property.keyRoving | Property | `prop.keyframes[i].roving` (read) | changes nothing | read; no file change |
| Property.keySelected | Property | none | changes nothing | read; no file change (selection is UI state) |
| Property.keySpatialAutoBezier | Property | `prop.keyframes[i].spatial_auto_bezier` (read) | changes nothing | read; no file change |
| Property.keySpatialContinuous | Property | `prop.keyframes[i].spatial_continuous` (read) | changes nothing | read; no file change |
| Property.keyTemporalAutoBezier | Property | `prop.keyframes[i].temporal_auto_bezier` (read) | changes nothing | read; no file change |
| Property.keyTemporalContinuous | Property | `prop.keyframes[i].temporal_continuous` (read) | changes nothing | read; no file change |
| Property.keyTime | Property | `prop.keyframes[i].time` (read) | changes nothing | read; no file change |
| Property.keyValue | Property | `prop.keyframes[i].value` (read) | changes nothing | read; no file change |
| Property.nearestKeyIndex | Property | `Property.nearest_key_index` (method) | changes nothing | read or query; no file change |
| Property.removeKey | Property | `Property.remove_key` (method) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 19-23): keys 10/90/70 at 0/1/2 s, remove_key(1); numKeys 2, valueAtTime(1) 40 (control without removal: 3 keys, 90) |
| Property.setAlternateSource | Property | `Property.alternate_source` (set) | not possible: py_aep 0.20.0 can set alternate_source only on an existing Media Replacement slot and has no way to create one (tried: can_set_alternate_source is False on Opacity and the setter raises ValueError) | aep-decode/proofs/ae2/a3/build2.py. On existing `ADBE Layer Source Alternate` slots (`ADBE Layer Overrides`), `.value` is None while `.alternate_source` reads/writes the 4-byte `blsi` item id (wrapper `CompItem` in `Media Replacement Comps`); omitted from `used_in` and `reduce_project` (aep-decode/AGENTS.md:Essential Properties section) |
| Property.setInputLayerAndStage | Property | none | not possible: py_aep 0.20.0 has no way to write the input layer and stage (tried: no input-stage name in the py_aep source) | aep-decode/proofs/ae2/a3/explore.py |
| Property.setInterpolationTypeAtKey | Property | `Keyframe.in_interpolation_type`, `out_interpolation_type` (set) | render | after-effects.md:68,key.in_interpolation_type / out_interpolation_type = BEZIER |
| Property.setLabelAtKey | Property | `Keyframe.label` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a3/t4.aep: aerender opened and rendered it; py_aep re-reads key labels LAVENDER (5) and GREEN (9) after save and parse; no expression reads a key label and no render changes |
| Property.setLayerInputStage | Property | none | not possible: py_aep 0.20.0 has no way to write the layer input stage (tried: no input-stage name in the py_aep source) | aep-decode/proofs/ae2/a3/explore.py |
| Property.setPropertyParameters | Property | `Property.property_parameters` (set) | render | aep-decode/proofs/ae2/a3/t3.aep: Dropdown Menu Control set to 5 items, value 5 rendered 5 (expression value*10 = 50); control with the default 3 items and value 5 forced rendered 3 (After Effects clamps), 2 items gave 2. Item names are not readable by an expression |
| Property.setRovingAtKey | Property | `Keyframe.roving` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 43-46): 4 keys at 0/1/2/4 s, keys 2 and 3 roving; key(2).time 0.45 s and key(3).time 3.53 s (py_aep wrote 0.444 and 3.556); control without roving 1.0 and 2.0 |
| Property.setSelectedAtKey | Property | none | not possible | key selection is UI state; py_aep has no selected field |
| Property.setSpatialAutoBezierAtKey | Property | `Keyframe.spatial_auto_bezier` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 27-34): middle key spatial_auto_bezier True; valueAtTime(0.5) gave x 26.7, y 47.8 against 29.8, 45.1 for the same keys with zero tangents |
| Property.setSpatialContinuousAtKey | Property | `Keyframe.spatial_continuous` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a3/t1.aep (probes 35-42): aerender opened and rendered it; py_aep re-reads False and True; the rendered path was identical for False and True (valueAtTime 0.75 and 1.25 both x 34.1, y 67.5 / x 67.8, y 77.3), so After Effects draws no difference and no expression reads the flag |
| Property.setSpatialTangentsAtKey | Property | `Keyframe.in_spatial_tangent`, `out_spatial_tangent` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 27-32): key 0 out tangent [0,40,0], key 1 in tangent [-40,0,0]; valueAtTime(0.5) gave x 13.7, y 56.5 against 29.8, 45.1 for zero tangents |
| Property.setTemporalAutoBezierAtKey | Property | `Keyframe.temporal_auto_bezier` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 47-52): middle key temporal_auto_bezier True on 0/30/100; valueAtTime(0.5) 13.7 and (1.5) 63.5 against 14.9 and 65.5 for the default keys |
| Property.setTemporalContinuousAtKey | Property | `Keyframe.temporal_continuous` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 53-56): key ease in (10, 75) out (90, 25); without the flag velocityAtTime 0.995 gave 10 and 1.005 gave 89; with temporal_continuous True 10 and 12.9 (py_aep wrote out speed 10). The flag byte itself is not readable by an expression; what After Effects rendered is the ease the setter wrote |
| Property.setTemporalEaseAtKey | Property | `Keyframe.in_temporal_ease`, `out_temporal_ease` (set) | render | after-effects.md:68,in_temporal_ease / out_temporal_ease = [KeyframeEase(0, influence)] |
| Property.setValue | Property | none | render | aep-decode/AGENTS.md:196,prop.value = [50, 50, 100]; aep-decode/AGENTS.md:150 |
| Property.setValueAtKey | Property | `prop.keyframes[i].value` (set) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 14-18): keyframes[0].value = 20 and keyframes[1].value = 80 after add_key; key(1).value 20, key(2).value 80 |
| Property.setValueAtTime | Property | `Property.set_value_at_time` (method) | render | aep-decode/AGENTS.md:198,199,set_value_at_time; after-effects.md:68 |
| Property.setValuesAtTimes | Property | `Property.set_values_at_times` (method) | render | aep-decode/proofs/ae2/a3/t1.aep (probes 24-26): set_values_at_times([0,1,2], [10,60,30]); numKeys 3, key(2).value 60, valueAtTime(1.5) 45 |
| Property.valueAtTime | Property | `Property.value_at_time` (method) | changes nothing | read or query; no file change |
| effect add by match name | PropertyGroup | `layer.effects.add_property(match)` | render | after-effects.md:59,344 AE effects, no seed on 0.20.0; Invert, Tint, Gaussian Blur, CC Toner rendered; aep-decode/AGENTS.md:215,Adding any effect |
| effect add from the seed | PropertyGroup | `effects_seed.load_seed`, then `add_property` | render | after-effects.md:59,CC Toner in 2026 and 2027, CC Page Turn in 2026 |
| effect parameter value | Property | `effect.property(match).value = x` | render | aep-decode/AGENTS.md:212,Gaussian Blur Blurriness = 25, rendered |

### Not done

- `Property.addToMotionGraphicsTemplate`: Essential Graphics panel; no expression reads it
- `Property.addToMotionGraphicsTemplateAs`: Essential Graphics panel; no expression reads it
- `Property.setLabelAtKey`: key label colour; no expression reads it
- `Property.setSpatialContinuousAtKey`: flag has no rendered difference; check in the Graph Editor

## Masks, text, markers

Source: `areas/a4_masks_text_markers.md`.

| function | object | py_aep route | status | proof |
|---|---|---|---|---|
| MaskPropertyGroup.color | MaskPropertyGroup | `MaskPropertyGroup.color` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/uirows.aep rendered by aerender (Finished composition); py_aep re-reads [1.0, 0.502, 0.0] after save; the mask outline colour has no render or expression read |
| MaskPropertyGroup.inverted | MaskPropertyGroup | `MaskPropertyGroup.inverted` (set) | render | aep-decode/proofs/ae2/a4/masks.aep, frame 1: control mask centre 255 / corner 0; inverted centre 0 / corner 255 |
| MaskPropertyGroup.locked | MaskPropertyGroup | `MaskPropertyGroup.locked` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/uirows.aep rendered by aerender (Finished composition); py_aep re-reads True; no render or expression read |
| MaskPropertyGroup.maskFeatherFalloff | MaskPropertyGroup | `MaskPropertyGroup.mask_feather_falloff` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/masks4.aep: smooth, linear and unset falloff rendered the identical feather profile (253,252,250,244,231 ... 3,0 at x=0..120 step 8); py_aep re-reads 7213 (linear), also in aep-decode/proofs/ae2/a4/uirows.aep; no visible effect to measure |
| MaskPropertyGroup.maskMode | MaskPropertyGroup | `MaskPropertyGroup.mask_mode` (set) | render | aep-decode/proofs/ae2/a4/masks.aep, frame 1: SUBTRACT centre 0 / corner 255; NONE all 255; INTERSECT only the overlap 255; DIFFERENCE overlap 0; DARKEN overlap 128; LIGHTEN of two 50% masks overlap 128 vs ADD 192 |
| MaskPropertyGroup.maskMotionBlur | MaskPropertyGroup | `MaskPropertyGroup.mask_motion_blur` (set) | render | aep-decode/proofs/ae2/a4/masks.aep, frame 1, moving mask path, row y=32: OFF sharp (0,0,0,0,0,255,255 ...); ON blurred (0,0,0,0,0,22,122,224,255 ...); SAME_AS_LAYER with layer motion blur on equals ON; layer blur off + mask ON still blurred |
| MaskPropertyGroup.rotoBezier | MaskPropertyGroup | `MaskPropertyGroup.roto_bezier` (set) | render | aep-decode/proofs/ae2/a4/masks3.aep: same handled diamond, roto off vs on: pixel (52,32) 175 vs 255, (10,32) 216 vs 255 (py_aep replaces the handles with the derived ones); a zero-handle diamond (aep-decode/proofs/ae2/a4/masks2.aep) renders the same either way |
| TextDocument.applyFill | TextDocument | `TextDocument.apply_fill` (set) | render | after-effects.md:82,Text style |
| TextDocument.applyStroke | TextDocument | `TextDocument.apply_stroke` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 1: stroke on gives mean bright colour (227,0,1) vs control grey (192,192,192); aep-decode/proofs/ae2/a4/readt.aep expression style.applyStroke 100 vs 20 |
| TextDocument.autoHyphenate | TextDocument | `TextDocument.auto_hyphenate` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/g3b.aep and aep-decode/proofs/ae2/a4/g3h.aep: hyphenation on/off rendered identical line breaks (sums 322325/322292, same bbox) in narrow justified boxes; aep-decode/proofs/ae2/a4/uirows.aep py_aep re-reads True; not readable by expression |
| TextDocument.autoLeading | TextDocument | `TextDocument.auto_leading` (set) | render | aep-decode/proofs/ae2/a4/g1.aep: leading 60 bottom edge y=111 (cell 7); leading 60 then auto_leading True y=87 = control (cell 8); aep-decode/proofs/ae2/a4/readt.aep style.autoLeading 20 (off) vs 100 (control) |
| TextDocument.autoKernType | TextDocument | `TextDocument.auto_kern_type` (set) | render | aep-decode/proofs/ae2/a4/g3_8.aep, g3_12.aep: AVAVAWAT width max x 137 (NO_AUTO_KERN) vs 126 (METRIC_KERN and OPTICAL_KERN); bright pixels 919 / 913 / 906 |
| TextDocument.baselineDirection | TextDocument | `TextDocument.baseline_direction` (set) | render | aep-decode/proofs/ae2/a4/g3_8.aep: vertical text, default 431 bright px bbox x 93-106; VERTICAL_ROTATED 656 px x 86-108; CROSS_STREAM bbox x 55-144 |
| TextDocument.boxFirstBaselineAlignmentMinimum | TextDocument | `TextDocument.box_first_baseline_alignment_minimum` (set) | render | aep-decode/proofs/ae2/a4/g4.aep (MINIMUM_VALUE_ROMAN): minimum 40 first text row at y=35, minimum 80 at y=75 |
| TextDocument.boxInsetSpacing | TextDocument | `TextDocument.box_inset_spacing` (set) | render | aep-decode/proofs/ae2/a4/g2.aep cell 4: inset 20 moves the text to x 30-113, y 30-68 (control 10-147, y 10-76) |
| TextDocument.boxTextPos | TextDocument | `TextDocument.box_text_pos` (set) | render | aep-decode/AGENTS.md:277,add_box_text with box_text_pos, verified in AE 2027 |
| TextDocument.boxTextSize | TextDocument | `TextDocument.box_text_size` (set) | render | aep-decode/proofs/ae2/a4/g2.aep cell 5: box 100x60 wraps the text at x=93 (control 147) |
| TextDocument.digitSet | TextDocument | `TextDocument.digit_set` (set) | render | aep-decode/proofs/ae2/a4/g4.aep: '123 456' default/ARABIC bright px 321/322, bbox x 12; HINDI and FARSI 317, bbox x 10; aep-decode/proofs/ae2/a4/readt.aep expression style.digitSet differs between ARABIC and default |
| TextDocument.direction | TextDocument | `TextDocument.direction` (set) | render | aep-decode/proofs/ae2/a4/g2.aep cell 13: RIGHT_TO_LEFT paragraph puts the text at x 79-148 in the box (control starts at x 10) |
| TextDocument.endIndent | TextDocument | `TextDocument.end_indent` (set) | render | aep-decode/proofs/ae2/a4/g2.aep cell 1: end indent 40 wraps at x=102 (control 147), 4 lines instead of 3 |
| TextDocument.everyLineComposer | TextDocument | `TextDocument.every_line_composer` (set) | render | aep-decode/proofs/ae2/a4/g3b.aep cells 2-3: every-line composer on breaks 'Lorem ipsum / dolor sit amet', off 'Lorem ipsum dolor / sit amet' (bright px 2012 vs 2023) |
| TextDocument.fauxBold | TextDocument | `TextDocument.faux_bold` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 5: 774 bright px vs 614 control; aep-decode/proofs/ae2/a4/readt.aep style.isFauxBold 100 vs 20 |
| TextDocument.fauxItalic | TextDocument | `TextDocument.faux_italic` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 6: bbox right edge x=45 vs 42; aep-decode/proofs/ae2/a4/readt.aep style.isFauxItalic 100 vs 20 |
| TextDocument.fillColor | TextDocument | `TextDocument.fill_color` (set) | render | after-effects.md:82,Text style |
| TextDocument.firstLineIndent | TextDocument | `TextDocument.first_line_indent` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 14: text starts at x=41 vs 11; aep-decode/proofs/ae2/a4/readt.aep style.firstLineIndent 17 vs 0 |
| TextDocument.font | TextDocument | `TextDocument.font` (set) | render | after-effects.md:82,Text style |
| TextDocument.fontBaselineOption | TextDocument | `TextDocument.font_baseline_option` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 11: FONT_FAUXED_SUPERSCRIPT 228 bright px vs 614, bbox y 23-74 vs 24-87 |
| TextDocument.fontCapsOption | TextDocument | `TextDocument.font_caps_option` (set) | render | aep-decode/proofs/ae2/a4/readt.aep expression style.isAllCaps 100 (ALL_CAPS) vs 20; aep-decode/proofs/ae2/a4/g1.aep cell 10 renders the lowercase text as capitals (bbox bottom 80 vs 87) |
| TextDocument.fontObject | TextDocument | `TextDocument.font_object` (read only) | not possible | py_aep 0.20.0 has no way to write it: `td.font_object = 1` raises AttributeError (property has no setter); set the font through TextDocument.font |
| TextDocument.fontSize | TextDocument | `TextDocument.font_size` (set) | render | after-effects.md:82,Text style |
| TextDocument.hangingRoman | TextDocument | `TextDocument.hanging_roman` (set) | render | aep-decode/proofs/ae2/a4/g2.aep cells 11-12: opening quote hangs outside the box, text bbox x starts at 4 vs 10 |
| TextDocument.justification | TextDocument | `TextDocument.justification` (set) | render | after-effects.md:82,Text style |
| TextDocument.kerning | TextDocument | `TextDocument.kerning` (read only) | not possible | py_aep 0.20.0 has no way to write it: `td.kerning = 1` raises AttributeError (property has no setter); set the kerning type through TextDocument.auto_kern_type |
| TextDocument.leading | TextDocument | `TextDocument.leading` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 7: leading 60 second line bottom at y=111 vs 87; aep-decode/proofs/ae2/a4/readt.aep style.leading 63 vs auto |
| TextDocument.leadingType | TextDocument | `TextDocument.leading_type` (set) | render | aep-decode/proofs/ae2/a4/readt.aep expression style.leadingType: JAPANESE gives a different string than the default (length 10 vs 16) |
| TextDocument.ligature | TextDocument | `TextDocument.ligature` (set) | render | aep-decode/proofs/ae2/a4/g5.aep 'fi fl ffi' size 34: ligature on 140260 vs off 139521 vs unset 139514 (fi, fl, ffi drawn joined in the frame) |
| TextDocument.lineJoinType | TextDocument | `TextDocument.line_join_type` (set) | render | aep-decode/proofs/ae2/a4/g3_4.aep, stroke 14 'WZX': miter 1988 bright px, round 1841, bevel 1703 |
| TextDocument.lineOrientation | TextDocument | `TextDocument.line_orientation` (set) | render | aep-decode/proofs/ae2/a4/g3_4.aep cell 3: VERTICAL_RIGHT_TO_LEFT point text 'Hag Hag' bbox 13 wide x 70 tall |
| TextDocument.noBreak | TextDocument | `TextDocument.no_break` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/g3x_nb1.aep: True on box text that has to wrap made aerender report 'An unexpected error occurred while exporting a composition' (internal verification failure, unexpected match name searched for in group), no output; True on text that needs no wrap (aep-decode/proofs/ae2/a4/g3x_nbshort.aep) renders unchanged; aep-decode/proofs/ae2/a4/uirows.aep py_aep re-reads True; not readable by expression |
| TextDocument.spaceAfter | TextDocument | `TextDocument.space_after` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 13: space after 20 puts the second line's bottom at y=107 vs 87; aep-decode/proofs/ae2/a4/readt.aep style.spaceAfter 13 vs 0 |
| TextDocument.spaceBefore | TextDocument | `TextDocument.space_before` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 12: space before 20 puts the second line's bottom at y=107 vs 87; aep-decode/proofs/ae2/a4/readt.aep style.spaceBefore 11 vs 0 |
| TextDocument.startIndent | TextDocument | `TextDocument.start_indent` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cell 15 and aep-decode/proofs/ae2/a4/g2.aep cell 2: start indent 30 starts at x=41 vs 11, box text at x=49 vs 10 |
| TextDocument.strokeColor | TextDocument | `TextDocument.stroke_color` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cells 1-2: red stroke mean bright colour (227,0,1), green stroke (23,249,13) |
| TextDocument.strokeOverFill | TextDocument | `TextDocument.stroke_over_fill` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cells 1 and 4: stroke over fill mean colour (227,0,1); stroke under fill (221,71,79) (white fill shows through) |
| TextDocument.strokeWidth | TextDocument | `TextDocument.stroke_width` (set) | render | aep-decode/proofs/ae2/a4/g1.aep cells 1 and 3: width 6 bbox x 7-45, 1554 bright px; width 12 bbox x 4-48, 2454 px; aep-decode/proofs/ae2/a4/readt.aep style.strokeWidth 7 vs 1 |
| TextDocument.text | TextDocument | `TextDocument.text` (set) | render | after-effects.md:60; aep-decode/AGENTS.md:204,text changed in place (2025, 2026, 2027 files) |
| TextDocument.tracking | TextDocument | `TextDocument.tracking` (set) | render | after-effects.md:82,Text style |
| TextDocument.characterRange | TextDocument | `TextDocument.character_range` (method) | changes nothing | returns a range object or indexes; no file change |
| TextDocument.composedLineCharacterIndexesAt | TextDocument | `TextDocument.composed_line_character_indexes_at` (method) | changes nothing | returns a range object or indexes; no file change |
| TextDocument.composedLineRange | TextDocument | `TextDocument.composed_line_range` (method) | changes nothing | returns a range object or indexes; no file change |
| TextDocument.paragraphCharacterIndexesAt | TextDocument | `TextDocument.paragraph_character_indexes_at` (method) | changes nothing | returns a range object or indexes; no file change |
| TextDocument.paragraphRange | TextDocument | `TextDocument.paragraph_range` (method) | changes nothing | returns a range object or indexes; no file change |
| TextDocument.resetCharStyle | TextDocument | `TextDocument.reset_char_style` (method) | render | aep-decode/proofs/ae2/a4/g3_12.aep: bold + red stroke 8 + tracking 200 then reset renders sum 122523 = the plain default 'Hag' (aep-decode/proofs/ae2/a4/g3c.aep, sum 122523) |
| TextDocument.resetParagraphStyle | TextDocument | `TextDocument.reset_paragraph_style` (method) | render | aep-decode/proofs/ae2/a4/g3_12.aep: start indent 40 + space before 30 + right justify then reset renders sum 64687, bbox 12,11-52,33 = the unstyled box text (aep-decode/proofs/ae2/a4/g3x_nbshort.aep, same sum) |
| MarkerValue.chapter | MarkerValue | `MarkerValue.chapter` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression marker.key(n).chapter length: 'xyz' 29.8 % (expect 30), 'x' 9.8 % (10) |
| MarkerValue.comment | MarkerValue | `MarkerValue.comment` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).comment length x 10: 'ABCDE' 50.2 % (expect 50), 'AB' 20.0 % (20) |
| MarkerValue.cuePointName | MarkerValue | `MarkerValue.cue_point_name` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).cuePointName length x 10: 'cuep' 40.0 % (40), 'c' 9.8 % (10) |
| MarkerValue.duration | MarkerValue | `MarkerValue.duration` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).duration x 100: 0.4 s 40.0 %, 0.2 s 20.0 % |
| MarkerValue.eventCuePoint | MarkerValue | `MarkerValue.event_cue_point` (read only) | render | py_aep has no setter; it is the inverse of MarkerValue.navigation (set that). aep-decode/proofs/ae2/a4/markers.aep, expression key(n).eventCuePoint: navigation True gives 20 % (false), navigation False gives 100 % (true) |
| MarkerValue.frameTarget | MarkerValue | `MarkerValue.frame_target` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).frameTarget length x 10: 'frm' 29.8 % (30), 'f' 9.8 % (10) |
| MarkerValue.url | MarkerValue | `MarkerValue.url` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).url length x 5: 'http://a.b/cd' 65.1 % (65), 'u' 4.7 % (5) |
| MarkerValue.label | MarkerValue | `MarkerValue.label` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/markers2.aep: expression key(n).label is a number but reads 0 for both BLUE (8) and RED (1); file re-parsed gives 8 and 1; no render effect |
| MarkerValue.protectedRegion | MarkerValue | `MarkerValue.protected_region` (set) | render | aep-decode/proofs/ae2/a4/markers.aep, expression key(n).protectedRegion on a layer marker: True 100 %, False 20 % |
| MarkerValue.getParameters | MarkerValue | `MarkerValue.params` (read) | changes nothing | read; no file change |
| MarkerValue.setParameters | MarkerValue | `MarkerValue.params` (set) | not done: needs a look in the After Effects UI (left for the user) | aep-decode/proofs/ae2/a4/markers.aep and aep-decode/proofs/ae2/a4/uirows.aep rendered by aerender; py_aep re-parse gives {'zz': 'q'} / {'a': 'b'}; expression key(n).getParameters and .params are undefined |

### Not done

- `MaskPropertyGroup.color`: not done: needs a look in the After Effects UI (left for the user)
- `MaskPropertyGroup.locked`: not done: needs a look in the After Effects UI (left for the user)
- `MaskPropertyGroup.maskFeatherFalloff`: not done: needs a look in the After Effects UI (left for the user)
- `TextDocument.autoHyphenate`: not done: needs a look in the After Effects UI (left for the user)
- `TextDocument.fontObject`: not possible
- `TextDocument.kerning`: not possible
- `TextDocument.noBreak`: not done: needs a look in the After Effects UI (left for the user)
- `MarkerValue.label`: not done: needs a look in the After Effects UI (left for the user)
- `MarkerValue.setParameters`: not done: needs a look in the After Effects UI (left for the user)

## Render queue and output modules

Source: `areas/a5_render_queue.md`.

| function | object | py_aep route | status | proof |
|---|---|---|---|---|
| RenderQueue.queueNotify | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueue.item | RenderQueue | `render_queue.items` (read) | changes nothing | lookup; no file change |
| RenderQueue.pauseRendering | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueue.render | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueue.showWindow | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueue.stopRendering | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueue.queueInAME | RenderQueue | none | not possible | runtime action of the running application (render, pause, stop, Media Encoder, notifications, window); nothing in the .aep. aerender renders instead (aep-decode/AGENTS.md:Step 5) |
| RenderQueueItem.logType | RenderQueueItem | `RenderQueueItem.log_type` (set) | not done: needs a look in the After Effects UI (left for the user) | a5_v3.aep and a5_v4.aep rendered by aerender (no -comp); py_aep re-reads the value (ERRORS_AND_PER_FRAME_INFO) after parse, but the aerender log block is the same 962 bytes for ERRORS_ONLY, ERRORS_AND_SETTINGS and ERRORS_AND_PER_FRAME_INFO; aerender always writes the full log, so only the render queue panel shows the setting |
| RenderQueueItem.queueItemNotify | RenderQueueItem | `RenderQueueItem.queue_item_notify` (set) | not possible | a per-item notification of the running application, not stored in the .aep |
| RenderQueueItem.render | RenderQueueItem | `RenderQueueItem.render` (set) | render | a5_v3.aep: item with render=False produced 0 files while the 13 queued items rendered (aerender with no -comp) |
| RenderQueueItem.skipFrames | RenderQueueItem | `RenderQueueItem.skip_frames` (set) | changes nothing: After Effects does not store it | a5_v3.aep: skip_frames=1 on a 10-frame item still wrote 10 of 10 frames; a5_v5.aep: H.264 movie with skip_frames=1 has the same size, 10 frames and 25 fps as the control; py_aep's own note says After Effects reads 0 for every item it opens |
| RenderQueueItem.timeSpanDuration | RenderQueueItem | `RenderQueueItem.time_span_duration` (set) | render | a5_v3.aep: start 0.4 s, duration 0.8 s on a 2 s 25 fps comp wrote 20 frames numbered 10 to 29 (a probe layer with Opacity `time*50` measured 51 on frame 10 and 148 on frame 29 = 20 % and 58 %); the aerender log says Duration 0:00:00:20 |
| RenderQueueItem.timeSpanStart | RenderQueueItem | `RenderQueueItem.time_span_start` (set) | render | a5_v3.aep: start 0.4 s wrote frames from number 10 (opacity probe 51 = 20 %; control items starting at 0 measured 0); the aerender log says Start 0:00:00:10 |
| RenderQueueItem.applyTemplate | RenderQueueItem | `RenderQueueItem.apply_template` (method) | render | a5_v4.aep with the AE 2026.5 prefs files copied into the work folder and passed as ae_preferences_dir: 'Draft Settings' rendered 32 x 32 (control 64 x 64) and the log says Render Settings: Draft Settings, Quality: Draft, Resolution: Half; templates still live in the machine's AE preferences, not the .aep (aep-decode/AGENTS.md:28,How a project is put together) |
| RenderQueueItem.duplicate | RenderQueueItem | `RenderQueueItem.duplicate` (method) | render | a5_v3.aep: the duplicate of an item (start 0.4 s, duration 0.8 s), given its own output folder, wrote 20 frames numbered 10 to 29 like the original |
| RenderQueueItem.getSetting | RenderQueueItem | `RenderQueueItem.get_setting` (method) | changes nothing | read; no file change |
| RenderQueueItem.getSettings | RenderQueueItem | `RenderQueueItem.get_settings` (method) | changes nothing | read; no file change |
| RenderQueueItem.outputModule | RenderQueueItem | `item.output_modules` (read) | changes nothing | lookup; no file change |
| RenderQueueItem.remove | RenderQueueItem | `RenderQueueItem.remove` (method) | render | a5_v3.aep: an item built the same way as the others and then removed wrote nothing (its output folder stayed empty) while the others rendered |
| RenderQueueItem.saveAsTemplate | RenderQueueItem | none | not possible | a template is saved into the machine's AE preferences, not the .aep |
| RenderQueueItem.setSetting | RenderQueueItem | `RenderQueueItem.settings` (set) | render | a5_v3.aep: settings['Resolution'] = [2, 2] rendered 32 x 32 (control 64 x 64); the log says Resolution: Half. The value is an [x, y] pair of divisors, not a name |
| RenderQueueItem.setSettings | RenderQueueItem | `RenderQueueItem.settings` (set) | render | a5_v3.aep: settings = {'Resolution': [3, 3]} rendered 22 x 22 (log: Resolution: Third) |
| OutputModule.file | OutputModule | `OutputModule.file` (set) | render | a5_v3.aep: file set to a folder plus f_[#####].tif wrote the frames there (aerender with no -comp). Only a backslash path worked (drive letter, backslashes); the same path with forward slashes failed with 'The directory originally specified ... no longer exists' and error 6662, and the output folder has to exist already. This corrects after-effects.md:124: py_aep items have an output path once file is set |
| OutputModule.includeSourceXMP | OutputModule | `OutputModule.include_source_xmp` (set) | render | a5_v5.aep: comp with a PNG that carries an XMP packet, H.264 module, include_source_xmp True vs False: the True output's XMP gained xmpMM:Ingredients and xmpMM:Pantry naming the source file (False: neither); same size and frames. A TIFF sequence (the default format) showed no difference |
| OutputModule.postRenderAction | OutputModule | `OutputModule.post_render_action` (set) | render | a5_v3.aep: post_render_action = IMPORT; the aerender log line for that item reads 'Post-Render Action: Import' (all other items 'None'); the file output is unchanged. Whether After Effects imports the render is an action of the running application and was not looked at |
| OutputModule.applyTemplate | OutputModule | `OutputModule.apply_template` (method) | render | a5_v5.aep with the AE prefs files copied in: 'Photoshop' wrote f_00000.psd, 'Alpha Only' wrote an .avi, 'H.264 - Match Render Settings - 15 Mbps' wrote an .mp4 (ffprobe h264); the template replaces the output path, so set file after applying. py_aep also set a Crop of 1 to 2 px on the module after applying (final width 61 to 63 instead of 64); templates live in the machine's AE preferences, not the .aep (aep-decode/AGENTS.md:28,How a project is put together) |
| OutputModule.getSetting | OutputModule | `OutputModule.get_setting` (method) | changes nothing | read; no file change |
| OutputModule.getSettings | OutputModule | `OutputModule.get_settings` (method) | changes nothing | read; no file change |
| OutputModule.remove | OutputModule | `OutputModule.remove` (method) | render | a5_v3.aep: a second module with its own folder was added and removed: that folder stayed empty while the first module's folder got its frame |
| OutputModule.saveAsTemplate | OutputModule | none | not possible | a template is saved into the machine's AE preferences, not the .aep |
| OutputModule.setSetting | OutputModule | `OutputModule.settings` (set) | render | a5_v3.aep: settings['Crop'] = True, 'Crop Top' 8, 'Crop Left' 4 rendered 60 x 56 (ffprobe; control 64 x 64); 'Use Comp Frame Number' False with 'Starting #' 100 numbered the frames f_00100 and f_00101 |
| OutputModule.setSettings | OutputModule | `OutputModule.settings` (set) | render | a5_v3.aep: settings = {'Crop': True, 'Crop Bottom': 16} rendered 64 x 48 (ffprobe) |
| RQItemCollection.add | RQItemCollection | `RenderQueue.add` | render | a5_v3.aep: 14 items added with RenderQueue.add(comp) and an output file set each rendered through aerender with no -comp (13 queued items, 14 outputs; the log says Finished composition). Without an output file set the item has none (after-effects.md:124) |
| OMCollection.add | OMCollection | `RenderQueueItem.add` | render | a5_v3.aep: a second output module added to an item, with its own folder and Crop Right 10, wrote 54 x 64 frames next to the first module's 64 x 64 |

### Not done

none

## Functions of the list that no area table names

- Project, items, sources, import options: none
- Comps and layers: none
- Properties, keyframes, expressions, effects by match name: none
- Masks, text, markers: none
- Render queue and output modules: none
