"""Offline Phase 01 checks. Does not launch DCS."""

from __future__ import annotations

import sys
from pathlib import Path

from lupa import LuaRuntime

ROOT = Path(__file__).resolve().parents[2]
MOD = ROOT / "mod" / "FA-18E"

REQUIRED = [
    "entry.lua",
    "FA-18E.lua",
    "Views.lua",
    "comm.lua",
    "loadout.lua",
    "weapons.lua",
    "Cockpit/Scripts/devices.lua",
    "Cockpit/Scripts/device_init.lua",
    "Cockpit/Scripts/mainpanel_init.lua",
    "Input/FA-18E/keyboard/default.lua",
    "Input/FA-18E/joystick/default.lua",
    "Options/optionsDb.lua",
    "Options/optionsData.lua",
    "Options/options.dlg",
]

ENTRY_MARKERS = [
    'declare_plugin(self_ID',
    'InputProfiles',
    'Skins',
    'Options',
    'LogBook',
    'mount_vfs_model_path',
    'dofile(current_mod_path .. "/FA-18E.lua")',
    'make_flyable("FA-18E"',
    "plugin_done()",
]


def compile_lua(lua: LuaRuntime, path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    loader = lua.eval(
        "function(src, name) local loader = loadstring or load; local chunk, err = loader(src, name); return chunk ~= nil, err end"
    )
    ok, err = loader(source, str(path))
    if not ok:
        raise SystemExit(f"Lua syntax error in {path}: {err}")


def main() -> int:
    missing = [rel for rel in REQUIRED if not (MOD / rel).is_file()]
    if missing:
        print("Missing files:")
        for rel in missing:
            print(f"  {rel}")
        return 1

    entry = (MOD / "entry.lua").read_text(encoding="utf-8")
    for marker in ENTRY_MARKERS:
        if marker not in entry:
            print(f"entry.lua is missing contract marker: {marker}")
            return 1

    aircraft = (MOD / "FA-18E.lua").read_text(encoding="utf-8")
    for marker in ("M_empty = M_EMPTY", "M_fuel_max = M_FUEL", "wing_area = WING_AREA", "SFM_Data", "add_aircraft(FA_18E)"):
        if marker not in aircraft:
            print(f"FA-18E.lua is missing {marker}")
            return 1
    if "14552" not in aircraft or "6668" not in aircraft or "46.5" not in aircraft:
        print("FA-18E.lua does not carry the public planning masses and wing area")
        return 1

    lua = LuaRuntime()
    lua_files = sorted(MOD.rglob("*.lua"))
    for path in lua_files:
        compile_lua(lua, path)
        print(f"syntax ok: {path.relative_to(ROOT)}")

    shapes = [
        MOD / "Shapes" / "FA-18E.edm",
        MOD / "Shapes" / "FA-18E-crush.edm",
        MOD / "Cockpit" / "Shapes" / "Cockpit_FA-18E.edm",
    ]
    missing_shapes = [str(path.relative_to(ROOT)) for path in shapes if not path.is_file()]
    if missing_shapes:
        print("Placeholder EDM files are not present yet:")
        for rel in missing_shapes:
            print(f"  {rel}")
        return 2

    print(f"Checked {len(lua_files)} Lua files and the placeholder shapes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
