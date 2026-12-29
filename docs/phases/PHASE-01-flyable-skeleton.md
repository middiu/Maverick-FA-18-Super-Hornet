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

- [ ] `Saved Games\DCS\Mods\aircraft\FA-18E\entry.lua` loads without Lua errors
- [ ] Mission editor lists F/A-18E
- [ ] Player can enter the aircraft
- [ ] Hot start allows taxi or at least throttle response
- [ ] No files were written into the DCS program folder
- [ ] Changelog notes the temporary SFM

## Notes for the next phase

The placeholder mesh is disposable. Phase 02 replaces it. Keep the aircraft type id `FA-18E` stable from this phase onward.
