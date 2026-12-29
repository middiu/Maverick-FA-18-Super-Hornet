# Module architecture

## Runtime choice

Build a **standalone Saved Games aircraft**, not an overlay of the official F/A-18C.

| Layer | Technology |
| --- | --- |
| Plugin entry | `entry.lua` |
| Aircraft definition | Lua tables: mass, stations, lights, sounds |
| Temporary flight model | DCS SFM only for Gate A bring-up |
| Production flight model | C++ EFM DLL using the DCS EFM API |
| Avionics | Lua devices, one device per subsystem |
| Shared high-rate data | Optional C/C++ Lua module if Lua param handles become too slow |
| External and cockpit models | Blender source, exported to EDM |
| Textures | DDS, with source PSD/PNG kept out of the release zip if large |
| Input | DCS input profiles under `Input/` |
| Docs | Markdown in repo, PDF and kneeboard in the release |

## Repository layout to create in Phase 00

```
Maverick-FA-18-Super-Hornet/
  README.md
  LICENSE
  CHANGELOG.md
  docs/
  tools/
    install/
    build/
  src/
    efm/                  C++ EFM project
  mod/
    FA-18E/               this folder is what the installer copies
      entry.lua
      FA-18E.lua
      Views.lua
      comm.lua
      loadout.lua
      weapons.lua
      Bin/
      Cockpit/
        Shapes/
        Textures/
        Scripts/
          devices.lua
          device_init.lua
          Systems/
          Displays/
          Clickable/
      Doc/
      FM/
      Input/FA-18E/
      Liveries/FA-18E/
      Missions/
      Options/
      Shapes/
      Sounds/
      Textures/
      Theme/
  assets_src/             Blender, texture sources, not copied into Saved Games
```

The installed folder name is `FA-18E`. `entry.lua` must sit directly inside that folder.

## Install destination

Detect the active profile:

- `%USERPROFILE%\Saved Games\DCS\Mods\aircraft\FA-18E\`
- or `%USERPROFILE%\Saved Games\DCS.openbeta\Mods\aircraft\FA-18E\` if that profile is the one DCS last wrote

Never install into `DCS World\Mods\aircraft` unless a later DCS change makes Saved Games loading impossible. Document that exception if it happens.

## entry.lua contract

`entry.lua` must:

1. Call `declare_plugin` with a unique id `FA-18E`
2. Set `InputProfiles`, `Skins`, `Options`, `LogBook`
3. Mount model, texture, livery, and sound paths
4. `dofile` the aircraft definition
5. Call `make_flyable`
6. Call `plugin_done`

Gate A may use SFM (`FM` old-style or `avSimplest`) only long enough to prove loading. Gate B replaces it with the EFM DLL listed in `binaries`.

## Device map

Create devices in this order. IDs are reserved now so later phases do not renumber them.

| ID | Device | Phase |
| --- | --- | --- |
| 1 | Electric system | 06 |
| 2 | Fuel system | 06 |
| 3 | Engine / APU interface | 06 |
| 4 | Flight control computer interface | 05 |
| 5 | Hydraulic / gear / hook | 05 |
| 6 | HUD | 08 |
| 7 | UFCD | 08 |
| 8 | LDDI | 08 |
| 9 | RDDI | 08 |
| 10 | MPCD | 08 |
| 11 | Radar | 09 |
| 12 | SMS / weapons | 10 |
| 13 | ATFLIR | 11 |
| 14 | RWR | 11 |
| 15 | CMDS | 11 |
| 16 | Radio 1 | 07 |
| 17 | Radio 2 | 07 |
| 18 | TACAN | 07 |
| 19 | ILS / ICLS | 07 |
| 20 | INS / EGI | 07 |
| 21 | Datalink | 07 |
| 22 | Autopilot | 05 |
| 23 | JHMCS | 11 |
| 24 | Intercom / caution tones | 13 |
| 25 | Helmet / NVG optional | 11 |

Each device file lives under `Cockpit/Scripts/Systems` or `Displays` and is registered in `device_init.lua`.

## Draw arguments

Reserve argument ranges in `docs/ARGUMENT-MAP.md` during Phase 02:

- 0–38: DCS standard gear, flaps, airbrakes, hook, canopy, afterburner as applicable
- 39–199: flight controls and Super Hornet specific externals
- 200–449: reserved by the DCS external light, damage, and pylon list
- 450–499: cockpit switches and indicators
- 500+: lights, damage, and liveries as needed

Do not reuse an argument for two meanings.

## EFM responsibilities

The DLL owns:

- aerodynamic forces and moments
- engine spool, thrust, fuel flow
- gear, flap, speedbrake, hook drag contributions
- damage effects on forces
- draw arguments that are purely physical

Lua owns:

- cockpit logic
- displays
- weapons employment decisions
- electrical dependencies

The EFM and Lua communicate through DCS commands and named parameters. Document every parameter in `docs/PARAMETER-MAP.md` when it is added.

## Weapons

`loadout.lua` declares the 11 pylons. `weapons.lua` only adds a custom weapon if stock DCS has no usable CLSID. Prefer stock AIM-9, AIM-120, Mk 80, JDAM, HARM, and tanks.

## AI

Phase 16 adds an AI shape and a simplified FM so mission editors can place wingmen. The AI jet uses the same external model and liveries.

## Failure isolation

A missing optional asset must not prevent the aircraft from loading. Example: if a high-resolution texture is absent, fall back to the base texture and write a log line.
