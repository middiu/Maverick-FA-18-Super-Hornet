# Draw argument map

Reserved ranges. Cockpit arguments are filled in Phase 03.

| Range | Use |
| --- | --- |
| 0–38 | DCS standard animations where they apply |
| 39–199 | Super Hornet external controls and mechanisms |
| 200–449 | Reserved by DCS external lights, damage, and pylons |
| 450–499 | Cockpit switches, handles, and indicators |
| 500+ | Lights, damage, optional parts |

| Argument | Meaning | 0 | 1 | Phase |
| --- | --- | --- | --- | --- |
| 0 | Nose gear | retracted | extended | 02 |
| 1 | Nose gear compression | extended | compressed | 02 |
| 2 | Nose wheel steering | left | right | 02 |
| 3 | Right main gear | retracted | extended | 02 |
| 4 | Right main compression | extended | compressed | 02 |
| 5 | Left main gear | retracted | extended | 02 |
| 6 | Left main compression | extended | compressed | 02 |
| 8 | Wing fold | spread | folded | 02 |
| 9 | Right flap | up | down | 02 |
| 10 | Left flap | up | down | 02 |
| 11 | Right aileron | down | up | 02 |
| 12 | Left aileron | down | up | 02 |
| 13 | Right leading-edge flap | up | down | 02 |
| 14 | Left leading-edge flap | up | down | 02 |
| 15 | Right stabilator | trailing edge down | trailing edge up | 02 |
| 16 | Left stabilator | trailing edge down | trailing edge up | 02 |
| 17 | Right rudder | left | right | 02 |
| 18 | Left rudder | left | right | 02 |
| 21 | Dorsal speedbrake | closed | open | 02 |
| 25 | Arresting hook | stowed | down | 02 |
| 28 | Right afterburner glow | off | on | 02 |
| 29 | Left afterburner glow | off | on | 02 |
| 38 | Canopy | closed | open | 02 |
| 39 | Refueling probe | stowed | extended | 02 |
| 85 | Launch bar | up | down | 02 |
| 89 | Right nozzle | closed | open | 02 |
| 90 | Left nozzle | closed | open | 02 |
| 120 | Right LEX spoiler | closed | open | 02 |
| 123 | Left LEX spoiler | closed | open | 02 |
| 450 | Battery switch | off | on | 03 |
| 451 | APU switch | off | on | 03 |
| 452 | Left engine crank | off | crank | 03 |
| 453 | Right engine crank | off | crank | 03 |
| 454 | Gear handle | up | down | 03 |
| 455 | Flap switch | up | down | 03 |
| 456 | Hook handle | up | down | 03 |
| 457 | Launch bar handle | up | down | 03 |
| 458 | Canopy handle | closed | open | 03 |
| 459 | Light switch | off | on | 03 |

Arguments 200–209 are formation and landing lights on the DCS external argument list. On 29 Dec 2026, DCS stored cockpit argument 200 at 1.000 and left the battery switch still, while argument 38 moved the canopy.

Argument 21 is the speedbrake on this model so it stays aligned with the Phase 01 `net_animation` list. Some public aircraft-argument lists use 21 for a drag chute. This aircraft has no drag chute.
