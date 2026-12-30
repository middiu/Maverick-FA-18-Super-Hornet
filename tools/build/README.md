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

## Phase 01 offline checks

```powershell
python tools/build/make_placeholder_textures.py
python tools/build/check_phase01.py
```

Regenerate the Phase 02 external model with Blender 4.5 LTS and the official exporter zip:

```powershell
blender --background --python tools/build/export_external.py -- path\to\io_scene_edm-271648.zip
python tools/build/check_phase02.py
```

Regenerate the Phase 03 cockpit with the same Blender and exporter:

```powershell
blender --background --python tools/build/export_cockpit.py -- path\to\io_scene_edm-271648.zip
python tools/build/check_phase03.py
```

The Phase 01 placeholder exporter remains available for comparison:

```powershell
blender --background --python tools/build/export_placeholder.py -- path\to\io_scene_edm-271648.zip
```

The generated `.blend` files stay local. They embed the exporter material node groups and are gitignored.

## What this environment had on 29 Dec 2026

- CMake, Git, and Python 3.12 were present
- DCS World and Visual Studio were not installed
- Blender 4.5.18 portable and `io_scene_edm-271648.zip` were downloaded for the placeholder export
- Lua syntax was checked with the Python `lupa` package
- In-sim load and flight tests cannot run here until DCS World is installed
