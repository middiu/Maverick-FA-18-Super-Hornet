"""Offline checks for the Phase 03 cockpit."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHAPE = ROOT / "mod" / "FA-18E" / "Cockpit" / "Shapes" / "Cockpit_FA-18E.edm"
REPORT = ROOT / "build" / "phase03-export-report.json"
CLICKABLE = ROOT / "mod" / "FA-18E" / "Cockpit" / "Scripts" / "clickabledata.lua"
MAINPANEL = ROOT / "mod" / "FA-18E" / "Cockpit" / "Scripts" / "mainpanel_init.lua"
DEVICE = ROOT / "mod" / "FA-18E" / "Cockpit" / "Scripts" / "Systems" / "clickable_device.lua"

REQUIRED_SPOTS = [
    "PNT_BATTERY",
    "PNT_APU",
    "PNT_CRANK_L",
    "PNT_CRANK_R",
    "PNT_GEAR",
    "PNT_FLAPS",
    "PNT_HOOK",
    "PNT_LAUNCH",
    "PNT_CANOPY",
    "PNT_LIGHTS",
    "PNT_UFC_1",
    "PNT_LDDI_1",
    "PNT_RDDI_1",
    "PNT_MPCD_1",
]


def main() -> int:
    errors: list[str] = []
    if not SHAPE.is_file() or SHAPE.stat().st_size < 8000:
        errors.append("Cockpit_FA-18E.edm is missing or still the placeholder size")
    elif b"SW_Battery" not in SHAPE.read_bytes():
        errors.append("Cockpit_FA-18E.edm does not keep the battery switch mesh on its hinge")
    clickable = CLICKABLE.read_text(encoding="utf-8")
    mainpanel = MAINPANEL.read_text(encoding="utf-8")
    if "clickabledata.lua" not in mainpanel:
        errors.append("mainpanel_init.lua does not load clickabledata.lua")
    if 'common_script_path .. "clickable_common.lua"' not in clickable:
        errors.append("clickabledata.lua does not load clickable_common.lua")
    if "BOX_SIDE_Z_bottom" not in clickable or "BOX_SIDE_Z_top" not in clickable or "side =" not in clickable:
        errors.append("clickabledata.lua does not name the clickable box sides")
    if "animated" in clickable:
        errors.append("clickabledata.lua still sets animated on the cockpit switches")
    if ", 101," not in clickable or ", 450," in clickable or ", 200," in clickable:
        errors.append("clickabledata.lua does not keep the battery switch on argument 101")
    device = DEVICE.read_text(encoding="utf-8")
    if "set_argument_value" in device:
        errors.append("clickable_device.lua still writes the cockpit argument from Lua")
    for spot in REQUIRED_SPOTS:
        if spot not in clickable:
            errors.append(f"clickabledata.lua is missing {spot}")
    if REPORT.is_file():
        report = json.loads(REPORT.read_text(encoding="utf-8"))
        print(f"Cockpit triangles: {report['triangles']}")
        if report["triangles"] > 180000:
            errors.append("cockpit triangle count exceeds 180000")
        mpcd = report["displays"]["MPCD_m"]
        lddi = report["displays"]["LDDI_m"]
        if mpcd[0] * mpcd[1] <= lddi[0] * lddi[1]:
            errors.append("MPCD is not larger than the left DDI")
        for spot in REQUIRED_SPOTS:
            if spot not in report.get("clickspots", []):
                errors.append(f"export report is missing {spot}")
        boxes = report.get("clickspot_boxes_m", {})
        for spot in REQUIRED_SPOTS:
            size = boxes.get(spot)
            if not size or min(size) >= 0.99:
                errors.append(f"{spot} has no clickable box smaller than a unit connector")
    else:
        print("No local export report. Triangle count was not rechecked.")
    if errors:
        print("Phase 03 checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Phase 03 offline checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
