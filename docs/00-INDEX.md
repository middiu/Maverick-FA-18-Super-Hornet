# Documentation index

Read this file first. Then read `AGENT-PLAYBOOK.md`. Then implement the lowest unfinished phase in `phases/`.

## Reading order for a new agent

1. `docs/AGENT-PLAYBOOK.md`
2. `docs/01-VISION-AND-CONSTRAINTS.md`
3. `docs/02-LEGAL-AND-LICENSING.md`
4. `docs/05-ARCHITECTURE.md`
5. The current phase file under `docs/phases/`
6. Supporting references as the phase file directs:
   - `docs/03-RESEARCH-SOURCES.md`
   - `docs/04-AIRCRAFT-SPECIFICATION.md`
   - `docs/06-FIDELITY-GATES.md`
   - `docs/07-PERFORMANCE.md`
   - `docs/08-INSTALL-AND-UPDATE.md`
   - `docs/09-CONTROLS.md`
   - `docs/10-LIVERIES.md`
   - `docs/11-MANUAL-OUTLINE.md`
   - `docs/12-TESTING.md`
   - `docs/13-DCS-COMPATIBILITY.md`

## Phase list

| Phase | File | Outcome |
| --- | --- | --- |
| 00 | `phases/PHASE-00-foundation.md` | Repo skeleton, toolchain notes, license policy, issue hygiene |
| 01 | `phases/PHASE-01-flyable-skeleton.md` | Aircraft appears in DCS and can be selected |
| 02 | `phases/PHASE-02-external-model.md` | External EDM, LODs, animations, collision |
| 03 | `phases/PHASE-03-cockpit-model.md` | 3D cockpit, clickspots, pilot view |
| 04 | `phases/PHASE-04-flight-model.md` | EFM that matches public performance gates |
| 05 | `phases/PHASE-05-flight-controls.md` | FCS, trim, flaps, speedbrake, gear, hook, launch bar |
| 06 | `phases/PHASE-06-aircraft-systems.md` | Electrical, hydraulic, fuel, APU, engines, ECS |
| 07 | `phases/PHASE-07-navigation-comms.md` | Radios, TACAN, ILS/ICLS, INS, datalink basics |
| 08 | `phases/PHASE-08-displays.md` | HUD, UFCD, LDDI, RDDI, MPCD |
| 09 | `phases/PHASE-09-radar.md` | APG-79 air-to-air and basic air-to-ground |
| 10 | `phases/PHASE-10-weapons.md` | SMS, gun, 11 stations, stock DCS weapons |
| 11 | `phases/PHASE-11-sensors-ew.md` | ATFLIR, RWR, CMDS, JHMCS |
| 12 | `phases/PHASE-12-carrier-operations.md` | Catapult, Case I/III recovery, deck handling |
| 13 | `phases/PHASE-13-sounds.md` | Interior/exterior audio |
| 14 | `phases/PHASE-14-liveries.md` | Fleet grey plus Maverick-inspired schemes |
| 15 | `phases/PHASE-15-controls.md` | Input profiles, VelocityOne Flight Deck |
| 16 | `phases/PHASE-16-ai-aircraft.md` | AI F/A-18E for missions |
| 17 | `phases/PHASE-17-performance.md` | Frame-time, LOD, Lua budgets |
| 18 | `phases/PHASE-18-installer-updater.md` | Zip install, version check, GitHub releases |
| 19 | `phases/PHASE-19-manual.md` | Flight manual, kneeboard, quick start |
| 20 | `phases/PHASE-20-qa-missions.md` | Training missions and regression checklist |
| 21 | `phases/PHASE-21-fa18f-variant.md` | Two-seat F/A-18F after the E is stable |

## Status convention

Each phase file ends with an acceptance checklist. A phase is done only when every box can be demonstrated in DCS 2.9.34 or the then-current stable build, and the matching GitHub issue is updated.

## Issue tracking

Use GitHub issues on `middiu/Maverick-FA-18-Super-Hornet`. The mapping from phase to issue title is in `docs/ISSUE-BACKLOG.md`. When a phase starts, comment on its issue with the branch name. When it finishes, comment with the test evidence and close the issue if the agent has permission; otherwise leave a completion comment for the repository owner.
