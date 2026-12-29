# Phase 02 — External model

## Goal

Replace the placeholder with a Super Hornet external model that looks correct at DCS scale and animates the parts the flight model will drive.

## Prerequisites

- Phase 01 aircraft loads
- Blender LTS and the official EDM exporter installed
- License check complete for any downloaded mesh

## Research

- Wikimedia Commons Super Hornet photos for intakes, LEX, dogtooth, canted pylons, pizza-box antennas
- Candidate models in `docs/03-RESEARCH-SOURCES.md`
- EDM exporter docs and EDM-Tools
- Public dimensions in `docs/04-AIRCRAFT-SPECIFICATION.md`

## Implementation steps

1. Choose a source mesh only after recording its license in `docs/ASSET-REGISTER.md`. If no shippable mesh is available, model an original airframe from public photos and dimensions.
2. Scale to 18.31 m length, 13.62 m span, 4.88 m height.
3. Separate meshes for: fuselage, wings, folding outer wings, stabilators, rudders, ailerons, leading-edge flaps, trailing-edge flaps, LEX spoilers, speedbrake surfaces if modeled separately, gear, gear doors, hook, launch bar, canopy, nozzles, afterburner glow.
4. Add collision shells and a simplified damage model.
5. Create LOD0/LOD1/LOD2 within `docs/07-PERFORMANCE.md`.
6. Assign DCS materials and record them in `docs/MATERIAL-MAP.md`.
7. Animate arguments and record them in `docs/ARGUMENT-MAP.md`.
8. Add connectors for pylons 1–11, lights, refueling probe, catapult, and hook.
9. Export EDM and inspect in DCS Model Viewer.
10. Replace the Phase 01 shape in `FA-18E.lua`.
11. Apply a temporary grey texture if final liveries are not ready.

## Acceptance checklist

- [x] Model Viewer shows a Super Hornet silhouette, not a legacy Hornet. On 29 Dec 2026 Model Viewer showed a pointed nose, canopy, swept wings, twin canted tails, twin nozzles, and gear. The viewer texture looked yellow/green. The in-sim jet was grey.
- [x] Dimensions match the specification within 2 percent. Export measure: 18.299 m length, 13.62 m span, 4.81 m height.
- [x] Gear, flaps, canopy, hook, and nozzles animate. Arguments are listed in `docs/ARGUMENT-MAP.md`.
- [x] 11 pylon connectors exist
- [x] LOD triangle counts are recorded. LOD0 1496, LOD1 956, LOD2 452.
- [x] Asset register lists every imported source. No third-party mesh was imported.
- [x] Aircraft still loads in DCS. On 29 Dec 2026 the Phase 02 shape spawned at Kutaisi. The earlier texture, loadout, collision, damage-model, and FM errors were gone. A later retest of `da5e423` showed mission fuel at 14,700 lb, and F1 showed sky through the canopy.

The mesh is an original blockout with Super Hornet proportions: caret intakes, LEX, swept wings, folding outer panels, canted twin tails, and 11 stations. It is not a finished production model.

## Visual identity note

The mesh is a generic F/A-18E. Maverick identity comes from liveries in Phase 14, not from a unique sculpt, unless a public photo shows a filming-jet specific antenna or camera fairing that can be modeled as an optional part.
