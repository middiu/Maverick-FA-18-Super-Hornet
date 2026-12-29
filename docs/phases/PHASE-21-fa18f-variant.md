# Phase 21 — F/A-18F variant

## Goal

Add the two-seat F/A-18F after the E model is stable. This is not part of version 1.0.

## Prerequisites

- Version 1.0 released

## Research

- F model internal fuel is lower than the E model
- Rear cockpit has no HUD
- Filming used F/A-18F BuNo 165796 for some Tom Cruise back-seat footage

## Implementation steps

1. Create type id `FA-18F`.
2. Model the second cockpit and canopy.
3. Reduce internal fuel to the F-model planning value.
4. Decide single-player rear-seat behavior: AI WSO or player-switch. Multicrew is optional and depends on DCS community multicrew limits.
5. Add liveries, including a filming-hero F scheme if Phase 14 rules still hold.

## Acceptance checklist

- [ ] F/A-18F loads as a separate type
- [ ] Fuel and mass differ from the E model
- [ ] Rear cockpit is visible
- [ ] E model remains unchanged
