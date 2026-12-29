# Testing

## Environments

| Environment | What can be proven |
| --- | --- |
| No DCS installed | Lua syntax, folder contract, installer path logic, documentation |
| DCS installed, no Blender | Load test, mission editor, flight, systems |
| Full art toolchain | EDM export, Model Viewer, LODs |

If DCS is missing, do not mark a flight acceptance item as passed.

## Standard load test

1. Install the mod into a clean Saved Games profile.
2. Start DCS.
3. Search `Logs\dcs.log` for `FA-18E` and for `ERROR`.
4. Open the mission editor and place the aircraft.
5. Enter the cockpit and confirm the view is inside the cockpit mesh.

## Standard flight test

1. Hot start on a runway.
2. Taxi, take off, climb, turn, descend, land.
3. Confirm gear, flaps, and speedbrake animations.
4. Confirm no control inversion.

## Regression

Keep `docs/TEST-REPORT-TEMPLATE.md` results with each release candidate. A later phase must rerun Gate A and Gate B flight tests.

## Multiplayer smoke test

Host a two-client mission if possible. Both clients need the same mod version. Record whether an Integrity Check server accepts the client.
