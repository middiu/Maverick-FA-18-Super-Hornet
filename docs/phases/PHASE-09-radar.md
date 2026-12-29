# Phase 09 — Radar

## Goal

Provide an APG-79-inspired air-to-air radar and a basic air-to-ground map sufficient for employment of stock weapons.

## Prerequisites

- RDDI from Phase 08
- Electrical power and a working EFM

## Research

- Public APG-79 claims: AESA, simultaneous air and ground capability, longer-range tracks than the earlier APG-73
- Do not implement classified waveforms, ECCM, or NCTR databases
- Study how community modules expose DCS world objects to Lua radar devices

## Implementation steps

1. Create the radar device with OFF, STBY, and OPER.
2. Air-to-air modes: range-while-search, track-while-scan, single-target track.
3. Show tracks on the RDDI with range scale, azimuth, and altitude.
4. Support lock, unlock, and ACM boresight or vertical acquisition as a simplified public ACM set.
5. Add a basic air-to-ground map or EXP mode for target designation.
6. Feed target data to the HUD and SMS.
7. Document detection ranges as simulation values tuned for gameplay and public descriptions, not as claimed real APG-79 performance.

## Acceptance checklist

- [ ] Radar finds a fighter-sized AI target in clear weather
- [ ] Lock is stable enough to cue a missile
- [ ] Unlock and redesignation work
- [ ] Air-to-ground designation can mark a ground point or unit
- [ ] Manual states that radar performance is a simulation approximation
