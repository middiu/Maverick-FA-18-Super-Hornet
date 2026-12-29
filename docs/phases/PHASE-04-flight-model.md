# Phase 04 — External flight model

## Goal

Replace the temporary SFM with a C++ EFM that flies like a heavy carrier fighter and meets the public performance gates.

## Prerequisites

- Phase 01 load path works
- DCS `API` EFM template available on the build machine
- Visual Studio 2022 and CMake available

## Research

- https://modding.caffeinesimulations.com/Aircraft/EFM/EFM_API/
- DCS install `API` folder
- IGServal basic EFM template for structure only
- Public performance table in `docs/04-AIRCRAFT-SPECIFICATION.md`
- Re-check the Mach, thrust, and gun-ammo conflicts before tuning

## Implementation steps

1. Create `src/efm` as a CMake C++ project that builds `FA-18E.dll`.
2. Implement the required `ed_fm_*` exports.
3. Model two F414-class engines with idle, military, and afterburner thrust. Use the planning thrust values.
4. Model lift, drag, and moments for a 46.5 m² wing. Include flap, gear, and speedbrake drag.
5. Use the empty mass, internal fuel, and inertia appropriate to a 32,081 lb empty jet. Document inertia estimates as estimates.
6. Add ground handling, nosewheel steering, and wheel brakes.
7. Connect fuel burn to `ed_fm_change_mass` / internal fuel getters.
8. Point `entry.lua` at the DLL and remove the temporary SFM from the flyable path.
9. Run performance tests:
   - takeoff
   - military and afterburner climb
   - level acceleration
   - 7.5 g available only as a structural limit target, not as a guaranteed instantaneous turn
   - landing
10. Write measured results into `docs/test-reports/PHASE-04.md`.

## Acceptance checklist

- [ ] DLL loads on the current stable DCS
- [ ] Aircraft flies without SFM
- [ ] Afterburner produces a clear thrust increase
- [ ] Clean high-altitude speed is within 10 percent of the planning Mach gate, or the miss is explained with data
- [ ] Stall and landing are controllable
- [ ] Test report exists
- [ ] Temporary SFM is no longer the default

## JSBSim option

JSBSim via acEFM is allowed if the agent can show better handling. The shipped artifact is still one EFM DLL. Do not require the player to install JSBSim separately.
