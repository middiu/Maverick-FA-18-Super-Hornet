# Phase 08 — Displays

## Goal

Draw the Super Hornet display set: HUD, UFCD, LDDI, RDDI, and MPCD.

## Prerequisites

- Cockpit model from Phase 03
- Navigation data from Phase 07
- FCS and engine data from Phases 05–06

## Research

- Public page roles: left DDI stores/engine/caution, right DDI radar, MPCD map/HSI, UFCD CNI
- DCS render-target and indicator techniques from community docs

## Implementation steps

1. HUD: airspeed, altitude, heading, pitch ladder, flight path marker, velocity vector, AoA, Mach, gear/flap cues, weapon status line.
2. UFCD: COM1, COM2, TACAN, ILS, IFF placeholder, autopilot selects.
3. LDDI: engine page, fuel page, stores page placeholder, caution page.
4. RDDI: radar page placeholder until Phase 09, then replace.
5. MPCD: HSI and a simple moving map or steerpoint page.
6. Brightness controls.
7. Keep display update rates inside the performance budget.

## Acceptance checklist

- [ ] HUD is readable in day and night
- [ ] Each display can be powered from the electrical system
- [ ] UFCD can tune a radio and TACAN
- [ ] Engine page shows both engines
- [ ] Display update cost is recorded
- [ ] Manual cockpit tour matches the pages
