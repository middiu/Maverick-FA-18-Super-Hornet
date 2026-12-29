# Phase 20 — QA and training missions

## Goal

Prove version 1.0 with training missions and a full regression pass.

## Prerequisites

- Gate E content complete

## Implementation steps

1. Create missions: cold start, VFR pattern, TACAN recovery, carrier Case I, air-to-air intercept, air-to-ground JDAM or LGB.
2. Run every gate checklist again on the current stable DCS.
3. Fix release blockers only. File remaining issues for later versions.
4. Tag 1.0.0 only after the manual, installer, and performance report exist.

## Acceptance checklist

- [ ] Six training missions load and can be completed
- [ ] Gate E checklist is green
- [ ] Changelog lists the tested DCS version
- [ ] GitHub release contains the zip, checksum, and manual
