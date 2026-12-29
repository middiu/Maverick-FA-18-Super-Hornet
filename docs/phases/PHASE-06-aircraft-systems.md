# Phase 06 — Aircraft systems

## Goal

Support a cold start and a believable dependency chain: battery, APU, generators, hydraulics, fuel, engines.

## Prerequisites

- Phases 03–05 complete enough that switches and engine start can be tested

## Research

- Public descriptions: onboard APU, FADEC F414 engines, dual hydraulics, internal fuel plus external tanks
- Keep the model at "public systems" fidelity. Do not invent unpublished bus diagrams. If a detail is unknown, implement a simpler documented approximation and mark it in the manual as simplified.

## Implementation steps

1. Electrical device: battery, APU generator, left and right generators, essential bus.
2. APU start and shutdown.
3. Engine crank, light-off, idle, and shutdown for left and right engines independently.
4. Fuel device: internal tanks totaling the E-model internal fuel, feed to each engine, external tank fuel reported separately.
5. Hydraulic pressure dependent on engine or APU state, used by gear, flaps, hook, and flight controls.
6. Basic ECS / oxygen as on/off services needed for the checklist, not a full thermal model.
7. Caution lights for fire, APU, generators, hydraulics, and fuel.
8. Write the cold-start and shutdown checklists from the implemented switches only.

## Acceptance checklist

- [ ] Cold start checklist brings both engines to idle
- [ ] Either engine can be shut down independently
- [ ] Gear will not retract without hydraulic power
- [ ] Fuel decreases in flight and matches the EFM fuel getter
- [ ] External tanks add fuel and drag
- [ ] Manual chapter 5 matches the cockpit
