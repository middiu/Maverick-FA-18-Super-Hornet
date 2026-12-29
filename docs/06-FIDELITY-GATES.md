# Fidelity gates and release names

## Version names

| Version | Gate | Meaning |
| --- | --- | --- |
| 0.1.0 | A | Loads and flies. Placeholder art allowed |
| 0.2.0 | B | Custom EFM, first cockpit, land operations |
| 0.3.0 | C | Cold start and navigation |
| 0.4.0 | D | Combat systems at documented fidelity |
| 0.9.0 | E candidate | Carrier, sounds, liveries, controls, installer, draft manual |
| 1.0.0 | E | Manual complete, training missions, performance budget met |
| 1.1.0 | F | F/A-18F |

## Gate A acceptance

- DCS starts with the mod installed and no Lua error in `dcs.log`
- F/A-18E appears in the mission editor
- Player can take control
- Aircraft can take off and land on a runway
- Uninstall is deleting the `FA-18E` folder

## Gate B acceptance

- EFM replaces the temporary FM
- Gear, flaps, speedbrake, hook, canopy animate
- HUD shows airspeed, altitude, heading, and flight path
- Public performance gates in `docs/04-AIRCRAFT-SPECIFICATION.md` are tested and recorded

## Gate C acceptance

- Cold start can be completed from the checklist
- Radios, TACAN, and ILS work at a basic usable level
- Cockpit switches used by the checklist are clickable

## Gate D acceptance

- Radar can find and lock an air target
- Gun and at least AIM-9 and AIM-120 can be employed if those weapons exist in the test install
- One air-to-ground weapon can be employed
- RWR gives directional warning
- Countermeasures dispense

## Gate E acceptance

- Catapult launch and arrested landing succeed on a DCS carrier
- VelocityOne Flight Deck profile covers flight, HOTAS combat, gear, hook, and displays
- Installer or documented zip install works on a clean profile
- Manual covers every implemented system
- Performance budget is met on the reference hardware recorded in the test report

## What "realistic as possible" means here

Realistic means:

- public dimensions, masses, and station logic
- Super Hornet cockpit workflow, not an F-15C or FC3 cockpit
- carrier procedures that DCS can support
- handling that matches public speed, climb, and approach targets within a recorded tolerance

Realistic does not mean:

- classified radar or EW fidelity
- copying the official F/A-18C module
- claiming Navy NATOPS certification
