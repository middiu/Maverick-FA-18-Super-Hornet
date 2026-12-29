# Phase 14 — Liveries

## Goal

Ship fleet grey and the Maverick-inspired default look as original textures.

## Prerequisites

- Material map from Phase 02
- `docs/10-LIVERIES.md`

## Research

- Re-read the filming-jet and in-film color sources in `docs/03-RESEARCH-SOURCES.md`
- Collect public photos only as reference

## Implementation steps

1. Paint `usn_tactical_grey`.
2. Paint `maverick_dagger_blue` and set it as the default showcase livery in the README.
3. Paint `maverick_filming_hero` without trademarked logos unless permission exists.
4. Optionally paint Rooster and Hangman accent schemes.
5. Verify each livery in the mission editor and in flight.
6. Confirm liveries do not add meshes or extra draw calls beyond texture swaps.

## Acceptance checklist

- [ ] Default livery is recognizably the Maverick blue-accent scheme
- [ ] Fleet grey is available
- [ ] No movie stills or official logos are packed
- [ ] Livery folders follow DCS `description.lua` conventions
