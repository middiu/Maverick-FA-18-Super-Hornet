# Phase 15 — Controls and VelocityOne Flight Deck

## Goal

Ship complete input profiles, including Turtle Beach VelocityOne Flight Deck.

## Prerequisites

- Essential commands from earlier phases exist
- `docs/09-CONTROLS.md`

## Research

- Current VelocityOne product guide button map
- Confirm device names as they appear in DCS on Windows

## Implementation steps

1. Finish keyboard defaults.
2. Create a generic joystick profile.
3. Create VelocityOne stick and throttle profiles.
4. Bind dual throttles independently.
5. Write the one-page binding diagram.
6. Test gear, hook, trim, TDC, trigger, and weapon release on the HOTAS profile. If the hardware is not available, validate the profile files and leave a hardware test checkbox open.

## Acceptance checklist

- [ ] Keyboard can fly a full pattern
- [ ] Generic joystick profile exists
- [ ] VelocityOne profile files exist and name both devices
- [ ] Binding diagram is in `Doc/`
- [ ] Hardware test is recorded or explicitly marked blocked
