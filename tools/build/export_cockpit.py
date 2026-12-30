"""Build and export the original Phase 03 F/A-18E cockpit.

Run with Blender 4.5 LTS:
  blender --background --python tools/build/export_cockpit.py -- <exporter_zip>

The cockpit origin is the pilot eye. Views.lua places that origin with CockpitLocalPoint.
Blender frame: +X nose, +Z up, +Y right.
The EDM exporter maps Blender +Y onto the pilot's left, so authored Y is flipped on export.
No official Hornet cockpit mesh or texture is imported.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import export_external  # noqa: E402

REPORT_PATH = ROOT / "build" / "phase03-export-report.json"
SHAPE_PATH = ROOT / "mod" / "FA-18E" / "Cockpit" / "Shapes" / "Cockpit_FA-18E.edm"

# name, location, box size in meters. DCS treats a connector scaled to 1,1,1 as a point,
# so each clickspot keeps a non-unit scale that becomes the hover box.
SWITCH_BOX = (0.06, 0.06, 0.07)
BUTTON_BOX = (0.035, 0.035, 0.035)
DISPLAY_BOX = (0.04, 0.12, 0.12)
MPCD_BOX = (0.04, 0.18, 0.12)
CLICKSPOTS = [
    ("PNT_BATTERY", (0.22, -0.40, -0.19), SWITCH_BOX),
    ("PNT_APU", (0.30, -0.40, -0.19), SWITCH_BOX),
    ("PNT_CRANK_L", (0.38, -0.40, -0.19), SWITCH_BOX),
    ("PNT_CRANK_R", (0.46, -0.40, -0.19), SWITCH_BOX),
    ("PNT_GEAR", (0.50, -0.34, -0.16), SWITCH_BOX),
    ("PNT_FLAPS", (0.18, -0.40, -0.20), SWITCH_BOX),
    ("PNT_HOOK", (0.54, 0.36, -0.18), SWITCH_BOX),
    ("PNT_LAUNCH", (0.46, 0.36, -0.18), SWITCH_BOX),
    ("PNT_CANOPY", (0.10, 0.40, -0.14), SWITCH_BOX),
    ("PNT_LIGHTS", (0.26, 0.40, -0.20), SWITCH_BOX),
    ("PNT_UFC_1", (0.545, -0.06, -0.12), BUTTON_BOX),
    ("PNT_UFC_2", (0.545, -0.02, -0.12), BUTTON_BOX),
    ("PNT_UFC_3", (0.545, 0.02, -0.12), BUTTON_BOX),
    ("PNT_UFC_4", (0.545, 0.06, -0.12), BUTTON_BOX),
    ("PNT_LDDI_1", (0.545, -0.20, -0.24), DISPLAY_BOX),
    ("PNT_RDDI_1", (0.545, 0.20, -0.24), DISPLAY_BOX),
    ("PNT_MPCD_1", (0.545, 0.0, -0.34), MPCD_BOX),
]


def export_point(point: tuple[float, float, float]) -> tuple[float, float, float]:
    # Keep the authored +Y-right layout. The exporter's Y flip would otherwise mirror the cockpit.
    return (point[0], -point[1], point[2])


def add_box(name, center, size, material, collection):
    return export_external.box_mesh(name, export_point(center), size, material, collection)


def animate_switch(obj, argument: int, label: str, center: tuple[float, float, float], collection) -> None:
    # Animate a hinge empty, the same way the canopy and the external gear move.
    # A rotation keyed on the mesh itself exported, and Model Viewer did not move the switch.
    hinge = export_external.hinge(obj, obj.name + "_hinge", export_point(center), collection)
    export_external.animate_rotation(
        hinge,
        argument,
        label,
        [(100, (0.0, 0.0, 0.0)), (200, (35.0, 0.0, 0.0))],
    )


def add_click_connector(name: str, location: tuple[float, float, float], size: tuple[float, float, float], collection) -> None:
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "CUBE"
    empty.empty_display_size = 1.0
    empty.location = export_point(location)
    empty.scale = size
    collection.objects.link(empty)
    empty.EDMProps.SPECIAL_TYPE = "CONNECTOR"


def build() -> dict:
    export_external.clear_scene()
    panel = export_external.make_material("FA18E_Cockpit", ROOT / "mod" / "FA-18E" / "Cockpit" / "Textures" / "FA18E_cockpit.dds")
    dark = export_external.make_material("FA18E_PitDark", None, (0.08, 0.09, 0.10))
    glass = export_external.make_canopy_material("FA18E_HUDGlass")
    ddi = export_external.make_material("FA18E_DDI", None, (0.05, 0.12, 0.08))
    mpcd = export_external.make_material("FA18E_MPCD", None, (0.04, 0.10, 0.16))
    seat_mat = export_external.make_material("FA18E_Seat", None, (0.12, 0.12, 0.13))

    lod = export_external.new_collection("LOD_0_10")

    add_box("TubFloor", (0.05, 0.0, -0.42), (1.55, 0.86, 0.04), dark, lod)
    add_box("TubLeft", (0.05, -0.44, -0.18), (1.55, 0.04, 0.46), panel, lod)
    add_box("TubRight", (0.05, 0.44, -0.18), (1.55, 0.04, 0.46), panel, lod)
    add_box("TubRear", (-0.70, 0.0, -0.16), (0.05, 0.86, 0.50), panel, lod)
    add_box("GlareShield", (0.62, 0.0, -0.02), (0.16, 0.62, 0.05), dark, lod)
    add_box("MainPanel", (0.58, 0.0, -0.24), (0.06, 0.62, 0.38), panel, lod)
    add_box("LeftConsole", (0.18, -0.40, -0.26), (0.70, 0.16, 0.08), panel, lod)
    add_box("RightConsole", (0.18, 0.40, -0.26), (0.70, 0.16, 0.08), panel, lod)

    # HUD combiner sits above the glare shield, in front of the eye.
    add_box("HUDCombiner", (0.52, 0.0, 0.08), (0.01, 0.16, 0.12), glass, lod)
    add_box("HUDFrame", (0.54, 0.0, 0.02), (0.04, 0.20, 0.03), dark, lod)

    # Displays sit on the pilot-facing side of the main panel. The panel front is x=0.55.
    # Side DDIs are smaller than the center MPCD.
    add_box("UFCD", (0.545, 0.0, -0.12), (0.012, 0.18, 0.08), ddi, lod)
    add_box("LDDI", (0.545, -0.20, -0.24), (0.012, 0.13, 0.13), ddi, lod)
    add_box("RDDI", (0.545, 0.20, -0.24), (0.012, 0.13, 0.13), ddi, lod)
    add_box("MPCD", (0.545, 0.0, -0.34), (0.012, 0.22, 0.16), mpcd, lod)

    add_box("Stick", (0.22, 0.0, -0.28), (0.04, 0.04, 0.22), dark, lod)
    # Keep the left throttle aft of the battery switch. At x=0.16 it hid that switch
    # from the pilot view, and the Model Viewer scan then watched the APU box instead.
    add_box("ThrottleLeft", (0.06, -0.36, -0.20), (0.10, 0.05, 0.04), dark, lod)
    add_box("ThrottleRight", (0.06, -0.30, -0.20), (0.10, 0.05, 0.04), dark, lod)

    add_box("SeatPan", (-0.28, 0.0, -0.34), (0.38, 0.36, 0.06), seat_mat, lod)
    add_box("SeatBack", (-0.46, 0.0, -0.08), (0.08, 0.36, 0.48), seat_mat, lod)
    add_box("Headrest", (-0.46, 0.0, 0.18), (0.08, 0.22, 0.10), seat_mat, lod)

    canopy = add_box("CockpitCanopyRail", (0.10, 0.0, 0.28), (1.20, 0.70, 0.02), glass, lod)
    canopy_hinge = export_external.add_empty("CockpitCanopyHinge", export_point((-0.45, 0.0, 0.22)), lod)
    export_external.parent_keep(canopy, canopy_hinge)
    export_external.animate_rotation(
        canopy_hinge,
        38,
        "cockpit_canopy",
        [(100, (0.0, 0.0, 0.0)), (200, (0.0, -35.0, 0.0))],
    )

    switches = [
        ("SW_Battery", (0.22, -0.40, -0.19), 101, "battery"),
        ("SW_APU", (0.30, -0.40, -0.19), 102, "apu"),
        ("SW_CrankL", (0.38, -0.40, -0.19), 103, "crank_l"),
        ("SW_CrankR", (0.46, -0.40, -0.19), 104, "crank_r"),
        ("SW_Gear", (0.50, -0.34, -0.16), 105, "gear_handle"),
        ("SW_Flaps", (0.18, -0.40, -0.20), 106, "flap_switch"),
        ("SW_Hook", (0.54, 0.36, -0.18), 107, "hook_handle"),
        ("SW_Launch", (0.46, 0.36, -0.18), 108, "launch_handle"),
        ("SW_Canopy", (0.10, 0.40, -0.14), 109, "canopy_handle"),
        ("SW_Lights", (0.26, 0.40, -0.20), 110, "light_switch"),
    ]
    for name, center, argument, label in switches:
        switch = add_box(name, center, (0.03, 0.03, 0.04), dark, lod)
        animate_switch(switch, argument, label, center, lod)

    for name, location, size in CLICKSPOTS:
        add_click_connector(name, location, size, lod)

    bpy.context.view_layer.update()
    triangles = export_external.triangle_count(lod)
    report = {
        "triangles": triangles,
        "clickspots": [name for name, _location, _size in CLICKSPOTS],
        "clickspot_boxes_m": {name: list(size) for name, _location, size in CLICKSPOTS},
        "displays": {
            "LDDI_m": [0.13, 0.13],
            "RDDI_m": [0.13, 0.13],
            "MPCD_m": [0.22, 0.16],
        },
        "eye_origin": [0.0, 0.0, 0.0],
    }
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


def main() -> None:
    args = export_external.argv_after_dash()
    if not args:
        raise SystemExit("Pass the EDM exporter zip path after --")
    zip_path = Path(args[0])
    if not zip_path.is_file():
        raise SystemExit(f"Exporter zip not found: {zip_path}")
    export_external.enable_exporter(zip_path)
    report = build()
    if report["triangles"] > 180000:
        raise SystemExit("Cockpit triangle count exceeds the performance budget")
    blend_path = ROOT / "assets_src" / "cockpit" / "Cockpit_FA-18E.blend"
    blend_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    export_cockpit_edm(SHAPE_PATH)
    print("Exported Phase 03 cockpit EDM.")


def export_cockpit_edm(path: Path) -> None:
    # Background export leaves the EDM optimizer on. The optimized cockpit keeps
    # the switch animations, and Model Viewer still left the battery switch still.
    # Export with that optimizer off so each switch mesh stays under its hinge.
    from io_scene_edm.pyedm_platform_selector import pyedm

    original = pyedm.enable_model_optimization

    def disable_optimization(name, enabled):
        return original(name, False)

    pyedm.enable_model_optimization = disable_optimization
    try:
        export_external.export_edm(path)
    finally:
        pyedm.enable_model_optimization = original


if __name__ == "__main__":
    main()
