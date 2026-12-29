# Phase 05 — Flight controls, gear, hook, launch bar

## Goal

Give the jet Super Hornet-like control behavior: fly-by-wire command, trim, high-lift devices, gear, hook, and launch bar.

## Prerequisites

- Phase 04 EFM flies
- Phase 02 animations exist

## Research

- Public descriptions of quadruplex digital FBW, leading-edge flaps, trailing-edge flaps, LEX spoilers, differential stabilators, and speedbrake as combined surface deflection
- Do not copy classified control laws. Use a documented, tunable FCS that produces stable, carrier-capable handling.

## Implementation steps

1. Implement pitch, roll, and yaw command with rate limits and g-limiting near 7.5 g.
2. Schedule leading-edge and trailing-edge flaps with Mach and AoA using public qualitative behavior: more droop at low speed and high AoA.
3. Implement takeoff and landing flap settings.
4. Implement speedbrake as a coordinated surface deflection and add drag in the EFM.
5. Implement gear sequencing with door animations and weight-on-wheels.
6. Implement arresting hook and launch bar commands and animations.
7. Add a simple autopilot: attitude hold and altitude hold. Advanced modes can wait.
8. Drive external and cockpit animations from the same state.

## Acceptance checklist

- [ ] Trim works on all three axes
- [ ] Flaps change approach speed and animation
- [ ] Speedbrake decelerates the jet
- [ ] Gear retracts and extends with doors
- [ ] Hook and launch bar animate and report state to Lua
- [ ] Autopilot holds attitude without oscillation
- [ ] Manual quick-start lists the new controls
