# DCS compatibility

## Baseline

Planning date: 29 December 2026.  
Latest stable observed: **DCS World 2.9.34.31370**, 17 December 2026.  
Rechecked during Phase 00 on 29 December 2026: still **2.9.34.31370**.  
Source: https://updates.digitalcombatsimulator.com/

## Compatibility policy

- Support the current stable DCS World build.
- After each DCS update, run the load test and the standard flight test.
- If ED changes Lua device, EFM, or carrier interfaces, fix this module. Do not wait for a feature request.
- Record the tested DCS version in `CHANGELOG.md`.

## Known platform facts

- Official DCS includes F/A-18C, not F/A-18E/F.
- Community aircraft load from Saved Games `Mods\aircraft`.
- Steam and standalone both use the Saved Games profile. Some older installs still use `DCS.openbeta`.
- The official Blender EDM exporter supports Blender 4.2 LTS, 4.5 LTS, and 5.1 LTS according to the exporter README current at planning time. Re-check before installing.
- Exporter download page rechecked during Phase 00: latest file `io_scene_edm-271648.zip`, dated 23 Dec 2026. Source: https://mods.eagle.ru/blender_plugin/files.html

## Update checklist

1. Read the DCS changelog.
2. Launch DCS with the mod installed.
3. Check `dcs.log`.
4. Fly the standard flight test.
5. If the EFM DLL fails to load, rebuild against the current `API` headers.
6. Update the changelog with the DCS version.
