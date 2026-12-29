# Phase 12 — Carrier operations

## Goal

Launch from a DCS catapult and recover with the arresting hook.

## Prerequisites

- Hook, launch bar, FCS, and EFM from Phases 04–05
- A DCS map with a carrier, typically included with DCS World or a purchased map. Record which carrier was used.

## Research

- Community EFM carrier interface notes on Caffeine docs and ED forums
- Public Super Hornet carrier facts: launch bar, stronger gear, higher bringback than the legacy Hornet
- Case I and Case III as procedures, written originally for this module

## Implementation steps

1. Confirm the EFM receives catapult and wire events on the current DCS build.
2. Implement launch bar down, catapult hookup, and launch.
3. Implement hook down, trap, and bolter.
4. Tune approach AoA and power so a 3-degree-class approach is flyable. Record the target AoA used by the HUD bracket.
5. Add taxi director lights or a simple approach indexer if the model can support it.
6. Write kneeboard pages for catapult and Case I.

## Acceptance checklist

- [ ] Catapult launch succeeds from a cold or hot deck start
- [ ] Arrested landing succeeds
- [ ] Bolter is possible if the hook misses
- [ ] Approach handling is documented
- [ ] If the community carrier API is blocked on the current DCS build, the issue stays open and the limitation is explicit
