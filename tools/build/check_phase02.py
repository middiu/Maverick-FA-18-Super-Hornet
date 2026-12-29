"""Offline checks for the Phase 02 external model."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EDM = ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E.edm"
CRUSH = ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E-crush.edm"
REPORT = ROOT / "build" / "phase02-export-report.json"
LOADOUT = ROOT / "mod" / "FA-18E" / "loadout.lua"

SPEC = {"length": 18.31, "span": 13.62, "height": 4.88}


def main() -> int:
    errors: list[str] = []
    if not EDM.is_file() or EDM.stat().st_size < 20000:
        errors.append("FA-18E.edm is missing or still the Phase 01 placeholder size")
    if not CRUSH.is_file() or CRUSH.stat().st_size < 500:
        errors.append("FA-18E-crush.edm is missing")
    text = LOADOUT.read_text(encoding="utf-8")
    for number in range(1, 12):
        if f'connector = "Pylon" .. tostring(number)' not in text and f"Pylon{number}" not in text:
            # The Lua builds the name at runtime. Require the station call instead.
            if f"empty_station({number}," not in text:
                errors.append(f"loadout.lua is missing station {number}")
    if "UseFullConnectorPosition = true" not in text:
        errors.append("loadout.lua does not use the model connectors")
    if REPORT.is_file():
        report = json.loads(REPORT.read_text(encoding="utf-8"))
        for key, spec in SPEC.items():
            measured = report[f"{key}_m"]
            if abs(measured - spec) / spec > 0.02:
                errors.append(f"{key} {measured} m is outside 2 percent of {spec} m")
        connectors = set(report.get("connectors", []))
        for number in range(1, 12):
            if f"Pylon{number}" not in connectors:
                errors.append(f"missing connector Pylon{number}")
        for required in ("hook_point", "AIR_REFUELING_RECEPTACLE", "CATAPULT"):
            if required not in connectors:
                errors.append(f"missing connector {required}")
        if report["lod0_triangles"] > 120000 or report["lod1_triangles"] > 50000 or report["lod2_triangles"] > 15000:
            errors.append("LOD triangle count exceeds the performance budget")
        print(
            f"LOD triangles: {report['lod0_triangles']} / {report['lod1_triangles']} / {report['lod2_triangles']}"
        )
        print(f"Dimensions: {report['length_m']} x {report['span_m']} x {report['height_m']} m")
    else:
        print("No local export report. Dimension and connector counts were not rechecked.")
    if errors:
        print("Phase 02 checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Phase 02 offline checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
