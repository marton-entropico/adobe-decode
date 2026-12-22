# Properties, keyframes, expressions, effects by match name

Function list: the writable attributes and the methods of the After Effects scripting objects PropertyBase, PropertyGroup, Property (After Effects Scripting Guide; the list is `areas/_checklist.json`). Route: `py_aep` 0.20.0, snake_case names.
Proof: `after-effects.md:N` and `aep-decode/AGENTS.md:N` are line numbers in those files. Several of those proofs were run on 0.17.0 (pin note at the end of after-effects.md).
Inherited members (Layer's name and enabled come from PropertyBase; an AVLayer is also a Layer) are listed once, under the object that defines them in the guide.

## Functions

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

## Not done

- `Property.addToMotionGraphicsTemplate`: Essential Graphics panel; no expression reads it
- `Property.addToMotionGraphicsTemplateAs`: Essential Graphics panel; no expression reads it
- `Property.setLabelAtKey`: key label colour; no expression reads it
- `Property.setSpatialContinuousAtKey`: flag has no rendered difference; check in the Graph Editor
