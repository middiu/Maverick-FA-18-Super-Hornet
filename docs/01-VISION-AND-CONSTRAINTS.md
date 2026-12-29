# Vision and constraints

## Product vision

Build a free community DCS World module for the F/A-18E Super Hornet that a pilot can install without touching the DCS program folder, fly with a consumer HOTAS, and learn from a complete manual. The default aircraft should be immediately recognizable as the Maverick Super Hornet from *Top Gun: Maverick*, using original textures rather than movie assets.

The long-term fidelity target is a full-fidelity jet:

- custom external flight model
- clickable 3D cockpit
- Super Hornet displays and HOTAS logic
- carrier launch and recovery
- air-to-air and air-to-ground weapons that already exist in DCS
- radar, targeting pod, RWR, and countermeasures at a documented fidelity level

## Why this is a multi-phase project

Eagle Dynamics does not ship a public SDK for official-quality third-party modules. Community full-fidelity aircraft such as the A-4E-C are built from:

- Lua devices (`avLuaDevice`)
- a C++ External Flight Model DLL using the EFM API in the DCS `API` folder
- EDM models exported from Blender with the official Eagle Dynamics exporter

That path can produce a realistic aircraft. It cannot be finished in one pass. Official DCS modules are multi-year efforts. This plan therefore uses fidelity gates.

## Fidelity gates

| Gate | Player-visible result | Phases |
| --- | --- | --- |
| A | Aircraft loads, taxis, flies on a temporary SFM or early EFM, has a placeholder or first-pass model | 00–02 |
| B | Custom EFM, working gear/flaps/hook, basic HUD, land-based takeoff and landing | 03–05 |
| C | Cold start, electrical/fuel/engines, radios, TACAN, clickable cockpit | 06–08 |
| D | Radar, weapons, ATFLIR, RWR, countermeasures | 09–11 |
| E | Carrier ops, sounds, Maverick liveries, VelocityOne profile, installer, manual, training missions | 12–20 |
| F | F/A-18F two-seat variant | 21 |

Do not start Gate D systems on top of a broken Gate B flight model.

## Scope for version 1.0

In scope:

- Flyable F/A-18E
- Block II cockpit: HUD, UFCD, two DDIs, center MPCD
- Land and carrier operations
- Core weapons that DCS already simulates
- AI version of the same airframe
- Installer/updater, manual, input profiles

Out of scope for 1.0:

- EA-18G Growler
- Block III large-area display cockpit
- Multicrew F/A-18F
- Recreating classified radar, EW, or weapon performance
- Replacing or requiring the paid DCS F/A-18C module
- Darkstar, F-14, or other film aircraft

## Existing Super Hornet mods (do not fork)

| Mod | What it is | Why this project does not reuse it |
| --- | --- | --- |
| CJS Super Hornet | Popular F/A-18E/F/G overlay that requires the official F/A-18C and has historically touched more than a simple Saved Games drop-in | Closed distribution, F/A-18C dependency, integrity-check risk |
| Spino7 F/A-18E FC3 | Lightweight mod using the F-15C cockpit | Not full fidelity, limited weapons, license says do not redistribute |
| Official DCS F/A-18C | Paid legacy Hornet | Different aircraft; assets are copyrighted |

This project is a standalone Saved Games module.

## User-facing requirements

- Realistic handling within public data limits
- Works with the latest stable DCS
- Easy install and update
- Good frame rate in cockpit and external views
- Comprehensive manual
- Controller support, including Turtle Beach VelocityOne Flight Deck
- Maverick visual identity as the default showcase livery, with a standard fleet grey livery also included

## Success definition for the planning milestone

The planning milestone is complete when:

- this documentation set is in the repository
- GitHub issues exist for every phase
- the next agent can start Phase 00 without rediscovering the architecture
