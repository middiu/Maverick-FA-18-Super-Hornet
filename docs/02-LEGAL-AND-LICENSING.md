# Legal and licensing

This is an unofficial fan project. It is not endorsed by Boeing, the U.S. Navy, Paramount Pictures, or Eagle Dynamics.

## Repository license

Until the owner chooses otherwise, original code and original documentation in this repository are intended to be released under the MIT License. Add a `LICENSE` file in Phase 00.

Third-party assets keep their own licenses. Record every imported asset in `docs/ASSET-REGISTER.md` with:

- source URL
- author
- license
- whether modification is allowed
- whether redistribution is allowed
- attribution text that must ship with the mod

## Allowed reuse

| Source | Allowed use |
| --- | --- |
| DCS World `API` folder EFM template on a machine that owns DCS | Use as the starting point for the project's own EFM DLL |
| Eagle Dynamics Blender EDM exporter | Use to export original or properly licensed models |
| DCS-OpenSource tools and Caffeine Simulations modding docs | Use as API references |
| Public U.S. government photos on Wikimedia Commons | Reference and, where the file is public domain, texture reference |
| CC-BY 3D models | Allowed if attribution is shipped and the model is remodeled to DCS requirements |
| Public-domain MakerWorld or similar meshes | Shape reference only unless topology, scale, and license are verified |
| DCS stock weapons already present in the user's DCS install | Reference by CLSID |

## Forbidden reuse

- Eagle Dynamics F/A-18C or any other paid-module assets
- Closed Super Hornet mods, including CJS and Spino7 packages
- A-4E-C files, unless the A-4E-C authors grant written permission
- NATOPS pages, figures, or checklists pasted into the repo or the player manual
- Movie screenshots, soundtrack, radio chatter, or Paramount logos
- Boeing marketing images unless Boeing's terms for that specific image allow reuse
- Non-commercial Sketchfab models if the packaged mod is freely redistributed
- Ripped game audio from DCS or any other title

## Trademarks and the film look

"Top Gun", "Maverick", character names, and squadron marks from the film are trademarks or protected production design. The repository name already uses "Maverick". Player-facing packaging should say:

> Unofficial community module. Not affiliated with Paramount Pictures, Boeing, the U.S. Navy, or Eagle Dynamics.

Livery implementation rules are in `docs/10-LIVERIES.md`. Paint original textures. Do not include the official Top Gun logo unless the owner obtains permission. Use a descriptive original tail emblem if permission is absent.

## Restricted technical manuals

Some F/A-18E/F NATOPS manuals circulate online with Distribution Statement C. This project must not copy those documents into the repository, the installer, or the player manual. Public planning numbers in `docs/04-AIRCRAFT-SPECIFICATION.md` come from Navy fact-file summaries, manufacturer pages, and secondary public references.

The player manual must be original writing about **this simulation**, not a reproduction of a Navy flight manual.

## Multiplayer integrity check

Servers with Integrity Check enabled may reject clients that have certain mods. This module must:

- live only in Saved Games
- avoid replacing official files
- document that IC servers may still refuse community aircraft

## Export and weapons

Simulate only publicly described employment of weapons that DCS already models. Do not add real-world classified seeker logic, EW techniques, or performance tables.
