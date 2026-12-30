# Draw argument map

Reserved ranges. Cockpit arguments are filled in Phase 03.

| Range | Use |
| --- | --- |
| 0–38 | DCS standard animations where they apply |
| 39–199 | Super Hornet external controls and mechanisms |
| 101–110 | Cockpit switches and handles, on the cockpit model only |
| 200–449 | Reserved by DCS external lights, damage, and pylons |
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
| 101 | Battery switch | off | on | 03 |
| 102 | APU switch | off | on | 03 |
| 103 | Left engine crank | off | crank | 03 |
| 104 | Right engine crank | off | crank | 03 |
| 105 | Gear handle | up | down | 03 |
| 106 | Flap switch | up | down | 03 |
| 107 | Hook handle | up | down | 03 |
| 108 | Launch bar handle | up | down | 03 |
| 109 | Canopy handle | closed | open | 03 |
| 110 | Light switch | off | on | 03 |

Cockpit arguments are separate from the external model. Arguments 101–110 are the cockpit switch range. On 30 Dec 2026, a DCS battery click on argument 450 reached the device and left the drawn cockpit argument at 0.000.

Argument 21 is the speedbrake on this model so it stays aligned with the Phase 01 `net_animation` list. Some public aircraft-argument lists use 21 for a drag chute. This aircraft has no drag chute.
