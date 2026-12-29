# Phase 13 — Sounds

## Goal

Give the jet original or properly licensed interior and exterior audio.

## Prerequisites

- Engines, gear, and weapons events exist

## Research

- Search for CC0 or CC-BY jet engine, switch, and wind recordings
- Do not rip DCS, film, or commercial sound libraries

## Implementation steps

1. Create a sound bank: cockpit ambience, external idle, military, afterburner, gear, flaps, hook, gun, missile launch, touchdown, RWR tones, master caution.
2. Drive sounds from Lua or EFM parameters already in the parameter map.
3. Keep files compressed and unique.
4. Record licenses in the asset register.

## Acceptance checklist

- [ ] Afterburner is audibly distinct from military power
- [ ] Gear and hook have movement sounds
- [ ] Gun and one missile launch are audible
- [ ] No unlicensed audio is shipped
