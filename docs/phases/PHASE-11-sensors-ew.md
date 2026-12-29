# Phase 11 — ATFLIR, RWR, countermeasures, JHMCS

## Goal

Add the public Block II sensor and self-protection set at simulation fidelity.

## Prerequisites

- Station 5 exists
- Displays and electrical power work

## Research

- ATFLIR is the usual Super Hornet targeting pod, carried on the left fuselage station
- RWR: ALR-67(V)3
- CMDS: ALE-47
- JHMCS: helmet cueing for off-boresight weapons
- Use DCS world sensor APIs. Do not invent classified pod performance.

## Implementation steps

1. ATFLIR on station 5: on/off, slew, zoom, white/black hot, point track, laser arm and fire if DCS supports a laser code.
2. Show ATFLIR video on a DDI.
3. RWR: detect DCS radar emitters, show quadrant or azimuth, launch warning if the API provides it.
4. ALE-47: chaff, flare, and a simple program.
5. JHMCS: helmet reticle, uncage AIM-9X if present, blanking near the HUD.
6. Optional later: IRST page stub only.

## Acceptance checklist

- [ ] ATFLIR video appears and can designate a ground target
- [ ] Laser-guided bomb employment works if a stock LGB exists
- [ ] RWR shows a searching or tracking emitter
- [ ] Chaff and flares dispense and decrement
- [ ] JHMCS can cue a high-off-boresight shot if AIM-9X exists
