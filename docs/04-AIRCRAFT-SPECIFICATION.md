# Aircraft specification (public planning data)

Use these values as the starting point for mass, geometry, and performance tests. Each number needs a source. If a later public source is better, update this file before changing the simulation.

Variant for version 1.0: **F/A-18E Block II**, Lot 26 or later cockpit and APG-79 class radar, as publicly described.

## Dimensions and masses

| Parameter | Planning value | Source |
| --- | --- | --- |
| Crew | 1 | Navy / Wikipedia |
| Length | 18.31 m (60 ft 1.25 in) | Wikipedia summary of public data |
| Wingspan | 13.62 m (44 ft 8.5 in) | Wikipedia |
| Height | 4.88 m (16 ft) | Wikipedia / Boeing |
| Wing area | 46.5 m² (500 sq ft) | Wikipedia |
| Empty weight | 14,552 kg (32,081 lb) | Wikipedia |
| Max takeoff weight | 29,937 kg (66,000 lb) | Navy / Boeing / Wikipedia |
| Internal fuel, F/A-18E | 6,668 kg (14,700 lb) | Wikipedia |
| Internal fuel, F/A-18F | 6,241 kg (13,760 lb) | Wikipedia |
| External tanks | up to 4 × 480 US gal | Wikipedia |
| Carrier bringback, E | 4,491 kg (9,900 lb) | Boeing |
| Design load factor | 7.5 g | Wikipedia, citing SAR |

RAAF public figures for the F model are close but not identical (length 18.3 m, span 13.6 m, MTOW 29,900 kg). Use the E-model planning values above for the flyable jet.

## Propulsion

| Parameter | Planning value | Source |
| --- | --- | --- |
| Engines | 2 × General Electric F414-GE-400 | Navy fact file |
| Afterburner thrust, each | 22,000 lbf (98 kN) class | Navy fact file / Wikipedia |
| Dry thrust, each | 13,000 lbf (58 kN) | Wikipedia. **Conflict:** Boeing page says up to 17,000 lbf. Keep 13,000 until a better public source is chosen and this file is updated. |

## Performance gates

These are acceptance targets, not a claim that every public source agrees.

| Parameter | Planning value | Source |
| --- | --- | --- |
| Max speed, clean, 40,000 ft | Mach 1.8 | Wikipedia / Navy summaries. **Conflict:** Boeing marketing lists Mach 1.6. Tune the EFM to the Navy/Wikipedia gate unless Phase 04 research replaces it. |
| Max speed, sea level | Mach 1.06 | Wikipedia |
| Air-to-air loadout speed, 36,000 ft | Mach 1.62 | Wikipedia, citing SAC summary |
| Service ceiling | 50,000 ft or higher | Navy / Boeing |
| Rate of climb | about 44,900 ft/min | Wikipedia |
| Approach / stall reference | 129 kn power-off stall, public summary | Wikipedia. Carrier approach speed must be researched separately in Phase 12. |

## Airframe features the 3D model and FM must show

- Longer fuselage and larger wing than the legacy Hornet
- Rectangular caret intakes
- Enlarged LEX
- Wing leading-edge dogtooth / snag
- Twin tails canted outboard
- 11 stations, underwing pylons canted slightly outboard
- Nose "pizza box" IFF antennas associated with the Rhino nickname
- Folding wings
- Launch bar, catapult holdback interface, arresting hook
- Probe-and-drogue refueling receptacle on the right nose

## Cockpit, Block II planning layout

Public descriptions agree on this arrangement:

- HUD
- UFCD touch display under the HUD for CNI: radios, TACAN, ILS, IFF, autopilot
- Left DDI: stores, engine, BIT, cautions
- Right DDI: radar and weapon video
- Center MPCD / 8x10 class color display: map, HSI, SA
- HOTAS: stick and dual throttles
- JHMCS on Block II

Do not copy DCS F/A-18C cockpit art. The Super Hornet center display is larger than the legacy Hornet center display.

## Sensors and defensive systems, public names only

- Radar: AN/APG-73 early, AN/APG-79 AESA on Block II
- Targeting: AN/ASQ-228 ATFLIR, typically station 5
- RWR: AN/ALR-67(V)3
- Dispenser: AN/ALE-47
- IDECM: AN/ALQ-214 on Block II
- Towed decoy: ALE-50 or ALE-55
- Radios: AN/ARC-210 class
- Datalink: MIDS / Link 16
- Optional later: IRST21 in a centerline tank

Simulate public functions only: search, track, designate, warn, dispense. Do not invent classified modes.

## Stations

Station numbering is left to right, 1 through 11.

| Station | Role | Public capacity class |
| --- | --- | --- |
| 1 | Left wingtip | AIM-9, 300 lb class |
| 2 | Left outboard wing | A/A or light A/G, 1,150 lb class |
| 3 | Left mid wing | Heavy A/G or tank, 2,500 lb class |
| 4 | Left inboard wing | Heavy A/G or tank, 2,875 lb class |
| 5 | Left fuselage | AIM-120 or ATFLIR, 700 lb class |
| 6 | Centerline | Tank, ARS, or A/G, 2,700 lb class |
| 7 | Right fuselage | AIM-120, 700 lb class |
| 8 | Right inboard wing | Heavy A/G or tank, 2,875 lb class |
| 9 | Right mid wing | Heavy A/G or tank, 2,500 lb class |
| 10 | Right outboard wing | A/A or light A/G, 1,150 lb class |
| 11 | Right wingtip | AIM-9, 300 lb class |

Maximum external payload planning value: 17,750 lb (8,050 kg).

## Weapons for version 1.0

Implement only weapons that exist in the player's DCS install. Phase 10 must inventory CLSIDs.

Priority set:

- M61A2 20 mm gun
- AIM-9M / AIM-9X if present
- AIM-120B/C if present
- Mk 82 / Mk 83 / Mk 84
- GBU-12 / GBU-38 / GBU-31 / GBU-32 if present
- AGM-88 if present
- AGM-65 if present
- 480 gal tanks

Later, if stock DCS provides them: AGM-84, AGM-154, AGM-84H, AIM-7.

Gun ammunition planning value: **412 rounds** (Wikipedia, citing a public NATOPS-derived summary). FAS lists 520 for the broader Hornet family. Do not change 412 until Phase 10 research updates this file.

## Visual identity

Default showcase livery: original Maverick-inspired scheme described in `docs/10-LIVERIES.md`.

Also ship:

- USN tactical grey fleet scheme
- filming-jet inspired scheme without trademarked logos unless permission exists
