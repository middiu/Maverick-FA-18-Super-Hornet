# Phase 10 — Weapons and stores

## Goal

Arm the 11 stations with stock DCS weapons and a working M61A2 gun.

## Prerequisites

- Pylon connectors from Phase 02
- SMS display placeholder from Phase 08
- Radar lock from Phase 09 for AIM-120 employment

## Research

- Station table in `docs/04-AIRCRAFT-SPECIFICATION.md`
- Inventory CLSIDs in the local DCS install. Record the inventory in `docs/WEAPON-CLSID-INVENTORY.md`
- Confirm gun ammunition count and update the specification if public evidence changes

## Implementation steps

1. Write `loadout.lua` for stations 1–11 with the public station limits.
2. Allow only legal combinations from the public station table. Reject wingtip tanks and centerline AIM-9.
3. Implement SMS: select station, select weapon, quantity, master arm, simulate/safe.
4. Implement gun with 412-round planning capacity, high/low rate if easy, otherwise one rate.
5. Implement AIM-9 uncage, growl if the stock weapon supports it, and launch.
6. Implement AIM-120 launch from a radar track.
7. Implement CCIP or CCRP for Mk 82/83/84 and one JDAM type if present.
8. Add external fuel tanks and update mass and drag.
9. Update the stores page.

## Acceptance checklist

- [ ] Mission editor can load a legal air-to-air and a legal air-to-ground loadout
- [ ] Illegal station combinations are blocked or warned
- [ ] Gun fires and ammunition counts down
- [ ] AIM-9 and AIM-120 can be fired if those CLSIDs exist
- [ ] One unguided and one guided bomb can be released if those CLSIDs exist
- [ ] Tanks affect fuel and drag
- [ ] CLSID inventory is committed
