# Changelog

## Unreleased

- Phase 02: replaced the placeholder external mesh with an original F/A-18E silhouette, LODs, control-surface animation, and 11 pylon connectors.
- Spawn fix: `make_flyable` now passes `nil` so DCS uses the temporary SFM, the placeholder livery reads textures from `Textures/`, each station has a clean `Launchers` entry, and collision shells use Damage.lua cell names.
- Cockpit view: the canopy uses alpha blending, the placeholder cockpit has a livery, and a new mission starts with full internal fuel.
- Cockpit view: the fuselage crown is opened under the canopy, and the placeholder cockpit origin is the eye point. On 29 Dec 2026, F1 showed sky through the canopy.
- Phase 03: replaced the placeholder cockpit box with an original Block II layout blockout, HUD, UFCD, two DDIs, a larger center MPCD, and clickspots for the cold-start controls.
- Phase 03: `clickabledata.lua` loads `clickable_common.lua` so `class_type` is defined before the cockpit panel starts.
- Phase 03: cockpit click connectors now export with a box scale. A unit-scale connector is a point, and the 29 Dec 2026 retest could not hover those points.
- Phase 03: the cockpit export flips Y so the left console stays on the left, clickspots sit on their controls, and switches are marked animated.
- Phase 03: cockpit switches now rotate on hinge empties. Model Viewer moved the canopy on argument 38 and left the battery switch still when the rotation was keyed on the mesh.
- Phase 03: clickable elements now name the connector box sides. Hover tooltips appeared without those sides, and a click did not move the battery switch.
- Phase 03: cockpit switches use arguments 450–459. Arguments 200–209 are DCS external light arguments. A click now sets the cockpit argument.
- Phase 03: the cockpit export leaves the EDM optimizer off so each switch mesh stays under its hinge. On the optimized `778ac4e` shape, Model Viewer rotated arguments 451–459 and left the battery switch on argument 450 still.
- Phase 03: the left throttle sits aft of the battery switch, and the left-console switches sit on the console. The earlier throttle position hid the battery switch from the pilot view.
- Phase 03: a cockpit click leaves the switch argument to the clickable element. The TF-51D Fuel Booster on this DCS install moves that way. Writing the argument from Lua changed the value the panel could read, and the cockpit mesh stayed in the rest pose.
- Phase 03: cockpit switches use arguments 101–110. On 30 Dec 2026, a DCS click on argument 450 reached the device and left the drawn cockpit argument at 0.000.
- Phase 03: on `01442ac`, Model Viewer rotated the battery on argument 101. The DCS click still left the drawn argument at 0.000 and the lever unrotated. The next check reads that argument again one second after the click.
- Phase 03: on `418b5e9`, the drawn argument stayed 0.000 one second after the battery click, and the lever stayed unrotated. The next check sets cockpit arguments 38 and 101 through parameter gauges.
- Phase 03: on `5c34524`, a parameter gauge set argument 101 to 1 with no click. DCS drew the battery lever rotated, and the cockpit reported drawn battery 1.000.
- Phase 03: cockpit switches now use the TF-51D two-position side list and no longer set animated.
- Phase 03: on `6d677b8`, the battery click reached the device, the drawn argument stayed 0.000, and the lever stayed unrotated. The next check invokes the battery clickable from Lua with value 1.
- Phase 03: on `d4e2d8c`, Lua invoked the battery clickable with value 1. Argument 101 read 1.000, and the battery lever rotated. A mouse click still reports value 1.375.
- Phase 03: on `610416e`, a stationary mouse click still reported value 1.375 and left the battery lever upright. TF-51D starts in clickable-only cursor mode. The F/A-18E cockpit now starts in that mode.
- Phase 03: on `afd3ad5`, clickable-only cursor mode still left the battery click at value 1.375 and the lever upright. The APU click reported 3.375. Those values match electric device 1 and engine device 3, each plus 0.375.
- Phase 03: on `82c83df`, a gear click reported value 5.375 and a UFCD 2 click reported value 7.250. The gear switch stayed still. Each mouse-click value matched that control's device id plus a fraction. Cockpit click commands now start at 3000.
- Phase 03: on `196d7b4`, an APU mouse click on command 3001 reported value 1.000, drew argument 102 at 1.000, and tilted the APU lever. The battery click on command 3000 printed no click line. The first cockpit click command is now 3001.
- Phase 03: on `d00ef20`, a battery mouse click reported value 1.000, drew argument 101 at 1.000, and moved the battery lever. The temporary click checks are removed.
- Phase 03: on `eef55a2`, a battery mouse click moved the battery lever after the temporary click checks were removed.
- Removed `Liveries/FA-18E/.gitkeep`. DCS tried to open that file as a livery zip.
- Phase 01: added the F/A-18E flyable skeleton, Saved Games installer, and a disposable placeholder mesh. The flight model is a temporary SFM and is not the production EFM.
- Phase 00: added the module directory tree, build-tool notes, and DLL ignore rules.
- Added the implementation plan, research notes, and phase documents for a standalone F/A-18E DCS module.
