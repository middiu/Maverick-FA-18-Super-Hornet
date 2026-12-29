# Phase 00 — Foundation

## Goal

Turn the empty repository into a project an implementation agent can build without inventing structure, license rules, or tracking.

## Prerequisites

- Planning documents in `docs/` are present
- GitHub issues from `docs/ISSUE-BACKLOG.md` exist

## Research

- Re-read https://updates.digitalcombatsimulator.com/ and record the current stable DCS version in `docs/13-DCS-COMPATIBILITY.md`
- Re-read https://modding.caffeinesimulations.com/links/
- Confirm Blender LTS versions supported by the current EDM exporter

## Implementation steps

1. Add `LICENSE` with the MIT text for original code and docs.
2. Add `.gitignore` for `/build/`, `*.dll`, Blender backups, and local DCS paths. Ignore only the repository-root build folder so `tools/build/` stays tracked. Do not ignore shipped `.edm` files.
3. Create the directory tree in `docs/05-ARCHITECTURE.md`. Empty directories may contain `.gitkeep`.
4. Create `docs/ASSET-REGISTER.md` with a header row and no imported assets yet.
5. Create `docs/ARGUMENT-MAP.md` and `docs/PARAMETER-MAP.md` with reserved ranges only.
6. Create `tools/build/README.md` listing required local tools: DCS World, Blender LTS, EDM exporter, Visual Studio 2022 Build Tools, CMake, Git.
7. Create `CHANGELOG.md` with an Unreleased section.
8. Close issue #1 if it is still open, then confirm issues #2–#25 match `docs/ISSUE-BACKLOG.md`.
9. Confirm every phase issue exists. Add labels if the repository owner wants them.

## Files to create

- `LICENSE`
- `.gitignore`
- `CHANGELOG.md`
- `docs/ASSET-REGISTER.md`
- `docs/ARGUMENT-MAP.md`
- `docs/PARAMETER-MAP.md`
- `tools/build/README.md`
- placeholder `.gitkeep` files for the module tree

## Acceptance checklist

- [x] Repository tree matches `docs/05-ARCHITECTURE.md`
- [x] License and gitignore exist
- [x] Asset register exists and is empty of unlicensed files
- [x] Compatibility doc names the current stable DCS version
- [ ] Phase 00 issue is updated with the commit hash. Blocked if the agent token cannot comment on issues.

## Do not do in this phase

- Do not import 3D models yet
- Do not write the EFM yet
