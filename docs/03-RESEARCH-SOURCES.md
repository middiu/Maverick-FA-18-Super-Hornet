# Research sources

An implementing agent must re-check these sources before building the related subsystem. Prefer primary public pages over forums.

## DCS platform and modding

| Topic | Source |
| --- | --- |
| DCS World | https://www.digitalcombatsimulator.com/en/ |
| Latest stable version | https://updates.digitalcombatsimulator.com/ |
| Release changelog | https://www.digitalcombatsimulator.com/en/news/changelog/release/ |
| Community modding docs | https://modding.caffeinesimulations.com/ |
| Useful links and reference mods | https://modding.caffeinesimulations.com/links/ |
| EFM API | https://modding.caffeinesimulations.com/Aircraft/EFM/EFM_API/ |
| EDM export overview | https://modding.caffeinesimulations.com/EDM-Export/Overview/ |
| OpenFlight / DCS-OpenSource | https://github.com/DCS-OpenSource |
| Modding guide repo | https://github.com/DCS-OpenSource/dcs-opensource-modding-guide |
| Blender EDM helper tools | https://github.com/DCS-OpenSource/EDM-Tools |
| Lua DLL template | https://github.com/DCS-OpenSource/LuaDLLTemplate |
| Official Blender EDM exporter | https://github.com/EagleDynamics/Blender-EDM-Exporter |
| Exporter downloads | https://mods.eagle.ru/blender_plugin/files.html |
| Blender modding handbook | https://thebgpikester.github.io/dcs-blender-modding-handbook/01-installation/ |
| Plugin entry.lua pattern | https://forum.dcs.world/topic/74145-dcs-mods-structure-how-to-create-your-plugin-from-scratch/ |
| Saved Games install layout | https://modhangar.com/guide/ |
| A-29B community module (SFM / glass cockpit reference) | https://github.com/luizrenault/a-29b-community |
| A-4E-C architecture reference (do not redistribute) | https://github.com/Community-A-4E/community-a4e-c |
| Basic EFM template | https://github.com/IGServal/DCS-Basic-EFM-Template |
| JSBSim bridge | https://github.com/Zaretto/acEFM |
| EFM hot-reload proxy | https://github.com/madwax/DCS_EFM_PROXY |

Planning baseline observed on 29 Dec 2026: DCS World stable **2.9.34.31370**, released 17 Dec 2026. Official DCS still has F/A-18C only; there is no official Super Hornet module.

Phase 00 recheck, 29 Dec 2026:

- https://updates.digitalcombatsimulator.com/ still reports stable 2.9.34.31370
- https://mods.eagle.ru/blender_plugin/files.html lists `io_scene_edm-271648.zip` as the newest exporter, dated 23 Dec 2026
- A-29B `entry.lua` remains a public SFM reference: https://github.com/luizrenault/a-29b-community/blob/main/entry.lua
- A-29B README says Lua systems may be reused in other non-paid DCS modules. Still reimplement; do not copy files unless a later phase records the exact license grant in the asset register.

Phase 01 recheck, 29 Dec 2026:

- Plugin layout rechecked against https://forum.dcs.world/topic/74145-dcs-mods-structure-how-to-create-your-plugin-from-scratch/
- SFM jet engine tables use `typeng = 1` and combined thrust in newtons. Public notes say the turbofan type is unused. Sources: https://forum.dcs.world/topic/77675-which-files-control-the-flight-model/ and the public SFM parameter notes attached on the ED forum.
- EDM export needs an `EDM_Default_Material` node. Mesh front faces +X. Source: https://modding.caffeinesimulations.com/EDM-Export/Mesh/
- Blender 4.5.18 LTS portable zip is available from the Blender mirror. The official download host returned HTTP 403 from this environment.
- Do not register the skeleton with `{nil, old = 6}` or another FC3 donor cockpit. That path borrows another module's cockpit.

## Aircraft public data

| Topic | Source |
| --- | --- |
| U.S. Navy fact file | https://www.navy.mil/Resources/Fact-Files/Display-Article/2166091/f-18a-d-hornet-and-fa-18ef-super-hornet-strike-fighter/ |
| Boeing product page | https://www.boeing.com/defense/fighters-and-bombers/fa-18-super-hornet-and-ea-18-growler |
| RAAF F/A-18F page | https://www.airforce.gov.au/aircraft/18f-super-hornet |
| GlobalMilitary summary | https://www.globalmilitary.net/aircraft/fa-18ef-super-hornet/ |
| Wikipedia F/A-18E/F | https://en.wikipedia.org/wiki/Boeing_F/A-18E/F_Super_Hornet |
| FAS overview and sample loads | https://man.fas.org/dod-101/sys/ac/f-18.htm |
| Public Boeing capability brief, approved for public release SPR-10-576-265 | Search for "F/A-18E/F Super Hornet" SPR-10-576-265 |
| Block II public summary | https://www.globalsecurity.org/military/systems/aircraft/f-18ef-block-ii.htm |
| Cockpit public description | https://www.aircraftinformation.info/JB_AIF/navy_fighters/f18_24.html |
| Wikimedia Commons photos | https://commons.wikimedia.org/wiki/Category:F/A-18E/F_Super_Hornet |
| Public-domain cockpit photo | https://commons.wikimedia.org/wiki/File:F-18E_cockpit_m02006112600499.jpg |

## Film aircraft and liveries

| Topic | Source |
| --- | --- |
| Film aircraft guide | https://www.flyajetfighter.com/top-gun-maverick-the-complete-aircraft-guide/ |
| Filming jets BuNo 165536, 165667, 165796 | https://theaviationist.com/2020/03/23/not-two-but-three-super-hornets-were-given-special-color-scheme-for-top-gun-maverick-filming/ |
| Second filming E model | https://theaviationist.com/2019/05/16/second-previously-unseen-u-s-navy-f-a-18e-in-top-gun-maverick-color-scheme-spotted-at-nas-oceana/ |
| Palm Springs museum airframe 165536 | https://vintageaviationnews.com/aviation-museum-news/palm-springs-air-museum-prepares-top-gun-maverick-f-a-18e-super-hornet-for-display.html |
| In-film Dagger color assignments | https://acecombat.wiki.gg/wiki/F/A-18E_Super_Hornet_-_Top_Gun:_Maverick |
| Decal sheet color notes FS36320 / FS36375 | https://www.scalemates.com/kits/zodemacom-top-gun-mavericks-dagger-team--1469070 |

Two different "Maverick" looks exist:

1. **Filming hero jet**: real VX-31 Super Hornets painted with blue striping, name on the canopy rail, modex 00.
2. **In-film Dagger aircraft**: tactical grey with character accent colors. Maverick is associated with blue accents.

Version 1.0 ships both as original fan liveries, plus standard fleet grey.

## 3D model candidates

Verify the license on the day of download. Do not import until `docs/ASSET-REGISTER.md` is updated.

| Candidate | URL | Planning note |
| --- | --- | --- |
| andertan Super Hornet, CC-BY | https://sketchfab.com/3d-models/boeing-fa-18ef-super-hornet-f71e9fea01e24fea9b1b380161d21d38 | Best first candidate if download and topology are usable |
| KOG_THORNS F/A-18E, CC-BY | https://sketchfab.com/3d-models/boeing-fa-18e-super-hornet-9e852037bf2141dcb3fda17013958131 | Check texture completeness |
| Yi Tsung Lee low-poly F/A-18F, CC-BY | https://sketchfab.com/3d-models/low-poly-11-fa-18f-superhornet-635e68b7a0d24ac29c10f5fb9110129f | LOD / AI candidate only |
| bohmerang F/A-18F, CC BY-NC-SA | https://sketchfab.com/3d-models/boeing-fa-18f-super-hornet-free-447caa975f534554a83f70f0877b73fb | Do not ship in a freely redistributed mod |
| MakerWorld print model, public domain claim | https://makerworld.com/en/models/1438772-f-a-18-super-hornet-3d-model | Print mesh, not sim-ready; shape reference only |

No public model found so far is DCS-ready. Expect retopology, real-world scale, separate control surfaces, LODs, collision shells, damage states, and a cockpit.

Phase 02 recheck, 29 Dec 2026: both CC-BY Sketchfab pages still allowed download, but the download API required a login. The shipped external model is original.

## Controllers

| Topic | Source |
| --- | --- |
| VelocityOne Flight Deck product page | https://www.turtlebeach.com/products/velocity-one-flight-deck |
| Australian store page supplied by the owner | https://au.turtlebeach.com/products/velocity-one-flight-deck |
| Product guide and button map | https://support.turtlebeach.com/s/article/VelocityOne-Flightdeck-Product-Guide?language=en_US |
| Community DCS button template | https://files.digitalcombatsimulator.com/en/files/3336618/ |

Turtle Beach lists DCS World as supported on Windows, with control mapping required.

## Install and update tools

| Tool | Source |
| --- | --- |
| Open Mod Manager | https://github.com/iquercorb/OpenModMan |
| OvGME mirror | https://github.com/jweisner/ovgme |

Primary install method is a zip extracted into Saved Games. A manager package is optional.

## Research tasks that remain open

These must be closed during the relevant phase and written back into the specification:

1. Confirm which weapon CLSIDs exist in a stock DCS World install without the F/A-18C module.
2. Resolve gun ammunition count: Wikipedia cites 412 rounds; older FAS text cites 520 for the Hornet family.
3. Resolve maximum Mach: Boeing marketing currently lists Mach 1.6; Navy/Wikipedia summaries list Mach 1.8.
4. Confirm dry thrust: Wikipedia lists 13,000 lbf; Boeing's public page currently lists "up to 17,000 pounds" per engine.
5. Confirm DCS carrier catapult and arresting-wire interfaces available to community EFMs.
6. Confirm radio API limits for community Lua devices on the current DCS build.
