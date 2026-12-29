# Performance budget

The module must stay flyable in VR and on a mid-range desktop. Record the test machine in every Gate E report.

## Reference targets

Use these budgets unless a later measurement on the owner's PC replaces them:

| Item | Budget |
| --- | --- |
| External LOD0 triangles | 120,000 or fewer |
| External LOD1 | 50,000 or fewer |
| External LOD2 | 15,000 or fewer |
| Cockpit triangles | 180,000 or fewer |
| Cockpit texture set | 4k for main panels, 2k for secondary, 1k for small switches |
| External texture set | 4k albedo/normal/roughmet for fuselage and wings |
| Lua device update | no device may do heavy work every frame unless it is a display |
| Display refresh | HUD and DDIs at 20–30 Hz unless a page needs more |
| EFM step | must remain stable at DCS simulation rate; no unbounded allocations per frame |
| Release zip | keep the first public zip as small as practical; source art stays in `assets_src` |

## Rules

- Export LODs. Do not ship a single high-poly mesh for all distances.
- Use DCS damage and collision meshes that are simpler than the render mesh.
- Draw displays to render targets. Do not rebuild static cockpit geometry every frame.
- Cache parsed weapon and nav data.
- Avoid per-frame `dofile`, global searches, or string-heavy logging.
- Sounds: short loops, compressed, no duplicate copies per livery.
- Liveries replace textures only. They must not add meshes.

## Measurement

Phase 17 records:

- cockpit FPS on the ramp, clean
- cockpit FPS in a 4-ship carrier mission
- external view FPS
- `dcs.log` Lua errors
- memory after mission load

If a budget is missed, reduce LODs, texture size, or display rate before adding features.
