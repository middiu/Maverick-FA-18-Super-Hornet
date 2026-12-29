# Install and update

## Player install, required path

1. Close DCS.
2. Download the release zip from GitHub Releases.
3. Extract so this file exists: `Saved Games\DCS\Mods\aircraft\FA-18E\entry.lua`
4. Start DCS and confirm F/A-18E appears in the mission editor.

The zip root must contain the `FA-18E` folder, not an extra wrapper folder.

## Profile detection

The installer script must:

1. Look for `Saved Games\DCS` and `Saved Games\DCS.openbeta`
2. Prefer the profile whose `Logs\dcs.log` is newest
3. Create `Mods\aircraft` if needed
4. Refuse to write into the DCS program directory

## Update

- GitHub Releases are the source of truth
- `entry.lua` `version` must match the release tag
- The updater checks the latest release tag, downloads the zip, and replaces the `FA-18E` folder
- User input bindings live in `Saved Games\DCS\Config\Input\FA-18E` and must not be deleted by an update
- Liveries installed by the user under `Saved Games\DCS\Liveries\FA-18E` must not be deleted

## Uninstall

Delete `Mods\aircraft\FA-18E`. Leave user bindings and user liveries unless the player asks to remove them.

## Integrity check

Document in the player README:

- this mod does not replace official files
- some multiplayer servers still block community aircraft
- if a server kicks the client, remove the mod folder and retry

## Optional managers

Provide an Open Mod Manager / OvGME compatible package only after the zip install works. The manager package must produce the same Saved Games layout.
