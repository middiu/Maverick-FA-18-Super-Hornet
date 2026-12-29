# Phase 18 — Installer and updater

## Goal

Make install and update a short, documented process.

## Prerequisites

- `docs/08-INSTALL-AND-UPDATE.md`
- A module folder that already loads

## Implementation steps

1. Finish `tools/install/Install-FA18E.ps1` with profile detection.
2. Add `tools/install/Update-FA18E.ps1` that reads the latest GitHub release.
3. Add `tools/install/Uninstall-FA18E.ps1` that removes only the mod folder.
4. Build a release zip whose root contains `FA-18E/entry.lua`.
5. Write the player install section in the README and Quick Start.
6. Test install, update, and uninstall on a clean profile.

## Acceptance checklist

- [ ] Clean install loads in DCS
- [ ] Update preserves bindings
- [ ] Uninstall removes the aircraft from the mission editor
- [ ] Zip layout is correct
- [ ] README install steps match the scripts
