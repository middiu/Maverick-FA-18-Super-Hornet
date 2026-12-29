# Phase 17 — Performance pass

## Goal

Meet the budgets in `docs/07-PERFORMANCE.md` or record an approved exception.

## Prerequisites

- Gates A–D content is in the sim

## Implementation steps

1. Measure cockpit and external FPS on the ramp and in a carrier mission.
2. Profile Lua devices and reduce any per-frame heavy work.
3. Check LOD switches and texture sizes.
4. Remove unused assets from the release folder.
5. Write `docs/test-reports/PHASE-17.md`.

## Acceptance checklist

- [ ] Budgets measured and recorded
- [ ] No Lua errors during the measurement missions
- [ ] Release folder contains only files the sim needs
