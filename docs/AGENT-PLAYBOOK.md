# Agent playbook

These rules apply to every implementation turn.

## Before writing code

1. Read `docs/00-INDEX.md` and this file.
2. Open the current phase document and follow it in order.
3. Search the web again for the subsystem you are about to implement. Prefer the sources in `docs/03-RESEARCH-SOURCES.md`. Record any new public source in that file.
4. Confirm the asset you want to reuse has a license that allows redistribution in this repository. If the license is missing or forbids redistribution, do not import the asset.

## Hard constraints

- Install only under the user's Saved Games DCS profile. Never modify files inside the DCS World installation.
- Do not copy Eagle Dynamics F/A-18C meshes, textures, sounds, Lua, DLLs, or cockpit art.
- Do not copy CJS Super Hornet, Spino7 FC3 Super Hornet, or any other closed or "do not redistribute" mod.
- Community A-4E-C may be **studied** as an architecture example. Its README forbids redistribution without permission. Reimplement patterns; do not paste its files.
- Do not paste NATOPS or other distribution-controlled manuals into this repository. Use public fact sheets, public manufacturer briefs, and secondary summaries. If a number exists only in a restricted manual, mark it `UNVERIFIED` and do not invent a replacement.
- Do not use Paramount logos, movie stills, ripped audio, or official Top Gun artwork. Liveries may be original paintings inspired by publicly described color schemes.
- Do not ship copyrighted 3D models whose license is non-commercial if the project may be redistributed freely. Prefer CC-BY or public-domain sources, then remodel as needed for DCS.
- Target the latest stable DCS World. At planning time that is 2.9.34.31370. After each DCS update, re-test the compatibility checklist in `docs/13-DCS-COMPATIBILITY.md`.

## Implementation style

- One phase per branch and pull request unless the phase document explicitly allows a split.
- Keep Lua devices small. One device, one responsibility.
- Put tunable numbers in data tables, not scattered literals.
- Every new clickable needs an input command, a tooltip, and a manual entry.
- Every new system needs a cold-start state, a hot-start state, and a failure or degrade path if the real aircraft has one that public sources describe.
- Prefer DCS stock weapons and sensors by CLSID. Create a new weapon only when no stock equivalent exists and the license allows it.

## Performance rules

Follow `docs/07-PERFORMANCE.md`. Do not add a visual or Lua feature that misses the frame-time budget without recording the exception on the phase issue.

## Testing rules

Follow `docs/12-TESTING.md`. A phase is not complete because the files exist. It is complete when the acceptance checklist has been run.

If DCS is not installed in the agent environment, the agent must still:

1. Validate Lua syntax.
2. Validate `entry.lua` structure against `docs/05-ARCHITECTURE.md`.
3. Record that in-sim testing is blocked and leave the phase issue open.

## Documentation rules

- Update the phase checklist.
- Update `CHANGELOG.md`.
- Update the manual outline or the manual itself if the player-facing behavior changed.
- Comment on the GitHub issue with what was done, what was tested, and what remains.

## When sources disagree

Public sources disagree on some Super Hornet figures (maximum Mach, gun ammunition, dry thrust). `docs/04-AIRCRAFT-SPECIFICATION.md` lists the planning values and the conflicting sources. Do not silently pick a new number. If later public data is better, update the specification file and the issue first, then change the simulation.
