# Phase 01 — Flyable skeleton

## Goal

Make DCS load a new aircraft named F/A-18E from Saved Games and allow the player to enter it.

## Prerequisites

- Phase 00 complete
- A legal placeholder mesh may be a simple original blockout exported to EDM. Do not use a ripped DCS Hornet.

## Research

- https://forum.dcs.world/topic/74145-dcs-mods-structure-how-to-create-your-plugin-from-scratch/
- A-29B `entry.lua` pattern: https://github.com/luizrenault/a-29b-community
- Caffeine docs for `declare_plugin` and `make_flyable`

## Implementation steps

1. Write `mod/FA-18E/entry.lua` following the contract in `docs/05-ARCHITECTURE.md`.
2. Write `FA-18E.lua` with public mass and wing area from `docs/04-AIRCRAFT-SPECIFICATION.md`.
3. Add a temporary SFM configuration so the jet can move. Mark the SFM as temporary in comments and in the changelog.
4. Add `Views.lua` with a cockpit eye point and external views.
5. Add a placeholder external shape name and a placeholder cockpit shape, or a temporary external-only view if the cockpit EDM is not ready. Prefer a simple original cockpit box over borrowing another module's cockpit.
6. Add minimal `Input/FA-18E` keyboard bindings for pitch, roll, yaw, throttle, gear.
7. Add a mission-editor icon or use a DCS default icon if a custom icon is not ready.
8. Write `tools/install/Install-FA18E.ps1` that copies `mod/FA-18E` into the detected Saved Games profile.
9. Run the load test in `docs/12-TESTING.md`.

## Acceptance checklist

- [x] `Saved Games\DCS\Mods\aircraft\FA-18E\entry.lua` loads without Lua errors. On 29 Dec 2026, DCS 2.9.34.31370 loaded the Saved Games module and the main menu showed F/A-18E 0.1.0. `dcs.log` had no Lua errors. DCS also logged `ZipDriver: Failed to open zip archive` for `liveries\FA-18E\.gitkeep`. That placeholder file is removed in the Phase 02 branch.
- [x] Mission editor lists F/A-18E. On 29 Dec 2026, searching `18E` showed F/A-18E and one aircraft was placed at Kutaisi as USA Player.
- [x] Player can enter the aircraft. On 29 Dec 2026, commit `da5e423` spawned at Kutaisi. F1 showed sky and sun through the canopy, the canopy rails, and the nose. The screen was no longer filled with close mesh. The default F1 frame did not show the runway.
- [x] Hot start allows taxi or at least throttle response. On the same retest, PageUp raised speed from 0 to 13 and the jet moved forward. Pitch input lifted the nose. A later retest showed mission-editor internal fuel at 100% and 14,700 lb.
- [x] No files were written into the DCS program folder. `tools/install/Install-FA18E.ps1` copies only into a Saved Games profile path and refuses an Eagle Dynamics program-folder destination.
- [x] Changelog notes the temporary SFM

Offline checks run on 29 Dec 2026:

- 16 module Lua files compiled
- `entry.lua` contains the architecture contract markers
- Placeholder `FA-18E.edm`, `FA-18E-crush.edm`, and `Cockpit_FA-18E.edm` exported with Blender 4.5.18 and `io_scene_edm-271648.zip`
- Installer copied the module into a temporary Saved Games-style folder

The in-sim load, spawn, cockpit entry, and throttle checks passed on 29 Dec 2026. The phase issue stays open until it can be closed from a token that can edit issues.

## Notes for the next phase

The placeholder mesh is disposable. Phase 02 replaces it. Keep the aircraft type id `FA-18E` stable from this phase onward.
