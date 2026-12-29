# Maverick F/A-18E Super Hornet for DCS World

Community full-fidelity DCS World module for the Boeing F/A-18E Super Hornet, with a default look inspired by the aircraft flown in *Top Gun: Maverick*.

The implementation plan is merged. Phase 01 adds a flyable skeleton with a temporary SFM and a disposable placeholder mesh. In-sim load testing still needs DCS World. Start at [`docs/00-INDEX.md`](docs/00-INDEX.md).

Install into Saved Games only:

```powershell
powershell -File tools/install/Install-FA18E.ps1
```

## Target

| Item | Value |
| --- | --- |
| Simulator | DCS World, latest stable. Planning baseline: **2.9.34.31370** (17 Dec 2026) |
| Aircraft | F/A-18E Block II (single seat). F/A-18F is a later variant |
| Fidelity goal | Clickable cockpit, custom EFM, carrier ops, weapons, sensors |
| Install | `Saved Games\DCS\Mods\aircraft\` only. No edits to the DCS install folder |
| Controllers | Keyboard/mouse plus HOTAS, including Turtle Beach VelocityOne Flight Deck |
| Default livery | Maverick-inspired tactical grey with blue accents (unofficial fan scheme) |

## What this project is not

- Not an official Eagle Dynamics module
- Not a reskin or file overlay of the paid DCS F/A-18C Hornet
- Not affiliated with Paramount, Boeing, the U.S. Navy, or Eagle Dynamics

## Documentation map

| Document | Purpose |
| --- | --- |
| [docs/00-INDEX.md](docs/00-INDEX.md) | How an agent should use this plan |
| [docs/AGENT-PLAYBOOK.md](docs/AGENT-PLAYBOOK.md) | Rules every implementation turn must follow |
| [docs/01-VISION-AND-CONSTRAINTS.md](docs/01-VISION-AND-CONSTRAINTS.md) | Goals, non-goals, fidelity gates |
| [docs/02-LEGAL-AND-LICENSING.md](docs/02-LEGAL-AND-LICENSING.md) | What may be reused |
| [docs/03-RESEARCH-SOURCES.md](docs/03-RESEARCH-SOURCES.md) | Sources for every subsystem |
| [docs/04-AIRCRAFT-SPECIFICATION.md](docs/04-AIRCRAFT-SPECIFICATION.md) | Public performance and systems data |
| [docs/05-ARCHITECTURE.md](docs/05-ARCHITECTURE.md) | Module layout and runtime design |
| [docs/phases/](docs/phases/) | Phase-by-phase implementation instructions |
| [docs/ISSUE-BACKLOG.md](docs/ISSUE-BACKLOG.md) | GitHub issue map |

## Progress

Track work on [GitHub Issues](https://github.com/middiu/Maverick-FA-18-Super-Hornet/issues). Implement one phase per pull request unless the phase document says otherwise.
