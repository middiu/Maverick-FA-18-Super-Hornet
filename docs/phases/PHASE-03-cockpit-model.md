# Phase 03 — Cockpit model

## Goal

Provide a 3D F/A-18E cockpit with a correct Block II panel layout, clickspots, and a usable pilot view.

## Prerequisites

- Phase 02 external model loads
- Public cockpit photos collected as references only

## Research

- Public-domain cockpit photo: https://commons.wikimedia.org/wiki/File:F-18E_cockpit_m02006112600499.jpg
- Layout description: HUD, UFCD, LDDI, RDDI, center MPCD
- Do not use DCS F/A-18C cockpit textures or meshes

## Implementation steps

1. Model the cockpit tub, glare shield, HUD combiner, UFCD, two DDIs, center display, left and right consoles, stick, dual throttles, and ejection seat.
2. Place the eye point for a seated pilot. Check it in DCS and in VR if available.
3. Create clickspots for every control that later checklists need: battery, APU, engine crank, throttles, gear, flaps, hook, launch bar, canopy, lights, UFC keys, DDI buttons.
4. Animate switches and record arguments.
5. Add a simple 6DOF canopy argument shared with the external model.
6. Export cockpit EDM and hook it up in the aircraft definition.
7. Add tooltips.

## Acceptance checklist

- [x] Pilot view sits in the seat and can see the HUD and all three head-down displays. On 29 Dec 2026, commit `3504c87` spawned at Kutaisi. F1 showed the F/A-18E blockout, the HUD, the UFCD, both DDIs, the larger center MPCD, and sky. The Su-25T cockpit was not loaded.
- [x] Center display is visibly larger than the side DDIs. Export sizes: DDI 0.13 x 0.13 m, MPCD 0.22 x 0.16 m.
- [x] Clickspots respond in the cockpit. The connectors and `clickabledata.lua` cover battery, APU, both cranks, gear, flaps, hook, launch bar, canopy, lights, UFCD keys, and one button on each head-down display. Later retests showed Battery, Left DDI, Right DDI, and MPCD tooltips on the matching sides. On `778ac4e`, DCS stored cockpit argument 450 at 1.000. A later screenshot review found the left throttle hid the battery switch, and the first visible left-console box was the APU switch. On 30 Dec 2026, Model Viewer loaded `112a225`. The battery switch was separately visible, argument 450 rotated it, and argument 451 rotated the APU switch. The DCS retest of `112a225` spawned at Kutaisi. F1 showed the cockpit, the battery tooltip appeared, and the battery click reached the device. The panel read argument 450 as 1.000, and the battery mesh stayed in the rest pose. The clickable element now owns the switch argument. On `da036ca`, the battery click reached the device, the drawn argument stayed 0.000, and the lever stayed unrotated. The cockpit switches now use arguments 101–110. On `01442ac`, Model Viewer rotated the battery on argument 101 and the APU on argument 102. The DCS battery click reached the device, printed drawn arg 0.000, and the lever stayed unrotated. The APU click did the same. On `418b5e9`, the battery click reached the device, the drawn argument stayed 0.000 both during the click and one second later, and the lever stayed unrotated. The APU click did the same. On `5c34524`, a parameter gauge set argument 101 to 1 with no click. The cockpit reported drawn battery 1.000, and the battery lever rotated. DCS can draw that switch. The click still leaves the drawn argument at 0.000. On `6d677b8`, the switches used the TF-51D two-position side list and did not set animated. The battery click reached the device, the drawn argument stayed 0.000, and the lever stayed unrotated. The APU click did the same. On `d4e2d8c`, Lua invoked the battery clickable with value 1. The cockpit showed `FA-18E click command 10000 value 1.000 drawn arg 1.000`, and the battery lever rotated. A mouse click still reports value 1.375 and leaves the drawn argument at 0.000. class_type.TUMB is 2 in clickable_common.lua, and the F/A-18E battery element uses that class. On `610416e`, a stationary mouse click reached the battery device, reported value 1.375, left the drawn argument at 0.000, and the lever stayed upright. The APU click did the same with value 3.375. The Battery and APU tooltips appeared before those clicks. TF-51D starts in clickable-only cursor mode. The F/A-18E cockpit started in clickable-and-camera mode. On `afd3ad5`, the cockpit started in clickable-only mode. A stationary battery click still reported value 1.375, left the drawn argument at 0.000, and the lever stayed upright. The APU click did the same with value 3.375. The battery switch is on electric device 1, and the APU switch is on engine device 3. On `82c83df`, a stationary battery click reported value 1.375 and drawn arg 0.000, and the lever stayed upright. A stationary gear click reported value 5.375 and drawn arg 0.000. A stationary UFCD 2 click reported value 7.250. The battery switch is on electric device 1, the gear switch is on gear device 5, and UFCD 2 is on UFCD device 7. Each mouse-click value matched that control's device id plus a fraction. A Lua clickable action with value 1 still moved the battery switch on `d4e2d8c`. Those mouse-click values are all above 1. DCS cockpit click commands start at 3000. On `196d7b4`, the cockpit commands started at 3000. The battery command was 3000. A stationary battery click printed no click line, and the battery lever stayed upright. The APU command was 3001. A stationary APU click showed `FA-18E click command 3001 value 1.000 drawn arg 1.000`, and the APU lever tilted. On `d00ef20`, the battery command was 3001. A stationary battery click at 3:31 PM Sydney on 30 Dec 2026 showed `FA-18E click command 3001 value 1.000 drawn arg 1.000`. One second later the drawn argument was still 1.000, and the battery lever had moved. The temporary click checks are removed. On `eef55a2`, a stationary battery click at 3:36 PM Sydney on 30 Dec 2026 moved the battery lever from a diamond rest pose to a tall vertical bar. The other left-console lever stayed a diamond. No temporary click line was shown.
- [x] No official Hornet cockpit assets are present. The mesh and Lua are original.
- [x] Cockpit triangle count is recorded. LOD0 is 372 triangles.

## Fidelity note

Displays may still be blank or show placeholder text. Phase 08 draws the real pages.
