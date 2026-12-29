# Build tools

Install these on the development machine before later phases. Phase 00 only records the toolchain. It does not require DCS to be present.

| Tool | Why | Notes |
| --- | --- | --- |
| DCS World | Load, fly, and inspect `dcs.log` | Target the current stable build. Planning baseline: 2.9.34.31370 |
| Blender LTS | Author external and cockpit meshes | Exporter README lists 4.2 LTS, 4.5 LTS, and 5.1 LTS |
| Eagle Dynamics Blender EDM exporter | Export `.edm` | https://mods.eagle.ru/blender_plugin/files.html — latest file observed 23 Dec 2026: `io_scene_edm-271648.zip` |
| DCS-OpenSource EDM-Tools | Clickable and animation helpers | https://github.com/DCS-OpenSource/EDM-Tools |
| Visual Studio 2022 Build Tools | Compile the EFM DLL | Desktop development with C++, MSVC v143, Windows SDK |
| CMake | Generate the EFM project | 3.18 or newer |
| Git | Source control | |
| Lua 5.1 | Syntax-check module scripts outside DCS | DCS uses Lua 5.1 |

## Local paths

Do not commit machine-specific paths. If a script needs the DCS install or Saved Games profile, read them from the environment or from `local-dcs-path.txt`, which is gitignored.

## What this environment had on 29 Dec 2026

- CMake and Git were present
- DCS World, Blender, Lua, and Visual Studio were not installed
- In-sim load and flight tests cannot run here until DCS World is installed
