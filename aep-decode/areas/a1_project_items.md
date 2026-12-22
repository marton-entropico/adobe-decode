# Project, items, sources, import options

Function list: the writable attributes and the methods of the After Effects scripting objects Project, Item, AVItem, FootageItem, FolderItem, ItemCollection, FootageSource, FileSource, SolidSource, PlaceholderSource, ImportOptions (After Effects Scripting Guide; the list is `areas/_checklist.json`). Route: `py_aep` 0.20.0, snake_case names.
Proof: `after-effects.md:N` and `aep-decode/AGENTS.md:N` are line numbers in those files. Several of those proofs were run on 0.17.0 (pin note at the end of after-effects.md).
Inherited members (Layer's name and enabled come from PropertyBase; an AVLayer is also a Layer) are listed once, under the object that defines them in the guide.

PlaceholderSource has no members of its own in the guide.

## Functions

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

## Not done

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
