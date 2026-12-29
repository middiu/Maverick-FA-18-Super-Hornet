# Phase 07 — Navigation and communications

## Goal

Let the pilot talk, navigate, and recover with TACAN and ILS/ICLS at a usable fidelity.

## Prerequisites

- Electrical power from Phase 06
- UFCD clickspots from Phase 03

## Research

- Public CNI set: ARC-210 class radios, TACAN, ILS, INS/EGI, Link 16 / MIDS
- Current community radio limits on the installed DCS build
- NavDataPlugin from DCS-OpenSource may be used if its license allows

## Implementation steps

1. Implement two radios with frequency and channel entry on the UFCD.
2. Confirm whether the community radio API can transmit on the current DCS build. If it cannot, document the limitation and still provide receive/display behavior that DCS allows.
3. Implement TACAN air-to-air and air-to-ground with bearing and range.
4. Implement ILS and carrier ICLS needles.
5. Implement a simplified INS/EGI with alignment on the ground and present position.
6. Implement waypoint steerpoints sufficient for a training mission.
7. Add a basic datalink SA picture only if DCS exposes the needed world data to Lua. Otherwise stub the page and record the gap.

## Acceptance checklist

- [ ] Radio frequencies can be changed from the UFCD
- [ ] TACAN tunes a DCS station and shows bearing
- [ ] ILS needles respond on a runway approach
- [ ] INS alignment completes on a cold start
- [ ] Any radio limitation is written in the manual
