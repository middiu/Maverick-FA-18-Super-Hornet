"""Build and export the disposable Phase 01 placeholder meshes.

Run with Blender 4.5 LTS:
  blender --background --python tools/build/export_placeholder.py -- <exporter_zip>

The geometry is an original blockout sized to the public F/A-18E dimensions.
It is not a Super Hornet model. Phase 02 replaces it.
Blender frame used here: +X nose, +Z up, +Y right.
"""

from __future__ import annotations

import sys
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[2]
LENGTH = 18.31
SPAN = 13.62
HEIGHT = 4.88


def argv_after_dash() -> list[str]:
    if "--" not in sys.argv:
        return []
    return sys.argv[sys.argv.index("--") + 1 :]


def enable_exporter(zip_path: Path) -> Path:
    bpy.ops.preferences.addon_install(filepath=str(zip_path), overwrite=True)
    bpy.ops.preferences.addon_enable(module="io_scene_edm")
    addon_dir = Path(bpy.utils.user_resource("SCRIPTS", path="addons")) / "io_scene_edm"
    blend = addon_dir / "data" / "EDM_Default_Material.blend"
    if not blend.is_file():
        raise RuntimeError(f"Default EDM material blend is missing: {blend}")
    with bpy.data.libraries.load(str(blend), link=False) as (data_from, data_to):
        data_to.node_groups = list(data_from.node_groups)
        data_to.materials = list(data_from.materials)
    if bpy.data.node_groups.get("EDM_Default_Material") is None:
        raise RuntimeError("EDM_Default_Material was not appended from the exporter blend.")
    return addon_dir


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.collections):
        for item in list(block):
            block.remove(item)


def make_material(name: str, texture: Path | None) -> bpy.types.Material:
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    output.location = (400, 0)
    tree = bpy.data.node_groups.get("EDM_Default_Material")
    if tree is None:
        raise RuntimeError("EDM_Default_Material node group is missing. Append the exporter material blend first.")
    try:
        group = nodes.new("EdmDefaultShaderNodeType")
    except RuntimeError:
        group = nodes.new("ShaderNodeGroup")
    group.location = (0, 0)
    group.node_tree = tree
    surface = group.outputs.get("BSDF") or group.outputs[0]
    links.new(surface, output.inputs["Surface"])
    if texture is not None and texture.is_file() and "Base Color" in group.inputs:
        image = bpy.data.images.load(str(texture))
        tex = nodes.new("ShaderNodeTexImage")
        tex.image = image
        tex.location = (-320, 0)
        links.new(tex.outputs["Color"], group.inputs["Base Color"])
    return material


def add_box(name: str, location: tuple[float, float, float], scale: tuple[float, float, float], material: bpy.types.Material) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj


def add_collision(name: str, location: tuple[float, float, float], scale: tuple[float, float, float]) -> None:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    props = obj.EDMProps
    props.SPECIAL_TYPE = "COLLISION_SHELL"


def export_edm(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    result = bpy.ops.edm.export(filepath=str(path))
    if "FINISHED" not in result:
        raise RuntimeError(f"EDM export failed for {path}: {result}")
    if not path.is_file() or path.stat().st_size < 64:
        raise RuntimeError(f"EDM export wrote no usable file: {path}")


def build_external(texture: Path) -> None:
    clear_scene()
    material = make_material("FA18E_Placeholder", texture)
    # Fuselage box, wings, twin tails, and simple gear posts. Dimensions follow the public spec.
    add_box("Fuselage", (0.0, 0.0, 0.35), (LENGTH, 1.70, 1.55), material)
    add_box("Wing", (-0.4, 0.0, 0.15), (4.2, SPAN, 0.18), material)
    add_box("TailLeft", (-7.4, -1.35, 1.55), (1.6, 0.12, 2.4), material)
    add_box("TailRight", (-7.4, 1.35, 1.55), (1.6, 0.12, 2.4), material)
    add_box("NoseGear", (5.4, 0.0, -1.15), (0.18, 0.18, 1.7), material)
    add_box("MainGearLeft", (-0.85, -1.70, -1.20), (0.22, 0.22, 1.8), material)
    add_box("MainGearRight", (-0.85, 1.70, -1.20), (0.22, 0.22, 1.8), material)
    add_collision("collision", (0.0, 0.0, 0.2), (LENGTH, SPAN, HEIGHT))


def build_cockpit(texture: Path) -> None:
    clear_scene()
    material = make_material("FA18E_Cockpit", texture)
    # DCS places the cockpit origin at the eye. Views.lua CockpitLocalPoint is {6.15, 1.05, 0.0}.
    # Blender frame: +X nose, +Z up, +Y right. These boxes are eye-relative and sit inside the canopy.
    # Canopy at the eye: half width 0.48 m, sill 0.68 m, crown 1.38 m. Fuselage sill is about 0.72 m.
    add_box("CockpitFloor", (0.05, 0.0, -0.30), (1.70, 0.78, 0.04), material)
    add_box("CockpitLeft", (0.05, -0.40, -0.12), (1.70, 0.04, 0.36), material)
    add_box("CockpitRight", (0.05, 0.40, -0.12), (1.70, 0.04, 0.36), material)
    add_box("CockpitRear", (-0.78, 0.0, -0.12), (0.04, 0.78, 0.36), material)
    add_box("CockpitDash", (0.72, 0.0, -0.22), (0.06, 0.70, 0.22), material)


def build_crush(texture: Path) -> None:
    clear_scene()
    material = make_material("FA18E_Placeholder", texture)
    add_box("Crush", (0.0, 0.0, 0.2), (6.0, 4.0, 1.2), material)


def main() -> None:
    args = argv_after_dash()
    if not args:
        raise SystemExit("Pass the EDM exporter zip path after --")
    zip_path = Path(args[0])
    if not zip_path.is_file():
        raise SystemExit(f"Exporter zip not found: {zip_path}")

    enable_exporter(zip_path)

    external_tex = ROOT / "mod" / "FA-18E" / "Textures" / "FA18E_grey.dds"
    cockpit_tex = ROOT / "mod" / "FA-18E" / "Cockpit" / "Textures" / "FA18E_cockpit.dds"

    if "cockpit-only" in args:
        build_cockpit(cockpit_tex)
        export_edm(ROOT / "mod" / "FA-18E" / "Cockpit" / "Shapes" / "Cockpit_FA-18E.edm")
        print("Exported the placeholder cockpit EDM.")
        return

    build_external(external_tex)
    blend_path = ROOT / "assets_src" / "external" / "FA-18E-placeholder.blend"
    blend_path.parent.mkdir(parents=True, exist_ok=True)
    # The blend embeds exporter material node groups, so it stays a local build artifact.
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    export_edm(ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E.edm")

    build_crush(external_tex)
    export_edm(ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E-crush.edm")

    build_cockpit(cockpit_tex)
    cockpit_blend = ROOT / "assets_src" / "cockpit" / "Cockpit_FA-18E-placeholder.blend"
    cockpit_blend.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(cockpit_blend))
    export_edm(ROOT / "mod" / "FA-18E" / "Cockpit" / "Shapes" / "Cockpit_FA-18E.edm")
    print("Exported Phase 01 placeholder EDM files.")


if __name__ == "__main__":
    main()
