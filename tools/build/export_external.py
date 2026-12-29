"""Build and export the original Phase 02 F/A-18E external model.

Run with Blender 4.5 LTS:
  blender --background --python tools/build/export_external.py -- <exporter_zip>

The mesh is an original airframe sized to the public F/A-18E dimensions.
No third-party mesh is imported. Sketchfab downloads required a login on
29 Dec 2026, so the CC-BY candidates were not used.

Blender frame: +X nose, +Z up, +Y right.
DCS Lua frame: +X nose, +Y up, +Z right.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Euler, Vector

ROOT = Path(__file__).resolve().parents[2]
LENGTH = 18.31
SPAN = 13.62
HEIGHT = 4.88
HALF_SPAN = SPAN / 2.0
NOSE_X = LENGTH / 2.0
TAIL_X = -LENGTH / 2.0

# Wheel contact sits below the origin so the Lua gear stations stay near the Phase 01 values.
GROUND_Z = -2.20
TAIL_TOP_Z = GROUND_Z + HEIGHT

REPORT_PATH = ROOT / "build" / "phase02-export-report.json"


def argv_after_dash() -> list[str]:
    if "--" not in sys.argv:
        return []
    return sys.argv[sys.argv.index("--") + 1 :]


def enable_exporter(zip_path: Path) -> None:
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


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in (
        bpy.data.meshes,
        bpy.data.materials,
        bpy.data.collections,
        bpy.data.actions,
        bpy.data.curves,
    ):
        for item in list(block):
            block.remove(item)
    scene = bpy.context.scene
    scene.frame_start = 0
    scene.frame_end = 200
    scene.frame_set(100)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"


def make_material(name: str, texture: Path | None, tint: tuple[float, float, float] | None = None) -> bpy.types.Material:
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    output.location = (400, 0)
    tree = bpy.data.node_groups.get("EDM_Default_Material")
    if tree is None:
        raise RuntimeError("EDM_Default_Material node group is missing.")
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
    elif tint is not None and "Base Color" in group.inputs:
        group.inputs["Base Color"].default_value = (tint[0], tint[1], tint[2], 1.0)
    return material


def make_canopy_material(name: str) -> bpy.types.Material:
    # Opaque canopy hid the runway from the cockpit view.
    material = make_material(name, None, (0.18, 0.22, 0.24))
    for node in material.node_tree.nodes:
        if node.bl_idname != "EdmDefaultShaderNodeType":
            continue
        node.transparency = "ALPHA_BLENDING"
        if "Base Alpha*" in node.inputs:
            node.inputs["Base Alpha*"].default_value = 0.18
        if "Opacity Value" in node.inputs:
            node.inputs["Opacity Value"].default_value = 0.18
    return material


def link_object(obj: bpy.types.Object, collection: bpy.types.Collection) -> None:
    for existing in list(obj.users_collection):
        existing.objects.unlink(obj)
    collection.objects.link(obj)


def new_collection(name: str) -> bpy.types.Collection:
    collection = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(collection)
    return collection


def mesh_object(name: str, verts: list[tuple[float, float, float]], faces: list[tuple[int, ...]], material: bpy.types.Material, collection: bpy.types.Collection) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(material)
    uv = mesh.uv_layers.new(name="UVMap")
    for loop in mesh.loops:
        co = mesh.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = ((co.x / LENGTH) + 0.5, (co.y / SPAN) + 0.5)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj


def mute_actions(objects: list[bpy.types.Object]) -> list[tuple[bpy.types.Object, bpy.types.Action | None]]:
    saved = []
    for obj in objects:
        action = obj.animation_data.action if obj.animation_data else None
        saved.append((obj, action))
        if obj.animation_data:
            obj.animation_data.action = None
        obj.rotation_euler = (0.0, 0.0, 0.0)
        obj.scale = (1.0, 1.0, 1.0)
    bpy.context.view_layer.update()
    return saved


def restore_actions(saved: list[tuple[bpy.types.Object, bpy.types.Action | None]]) -> None:
    for obj, action in saved:
        if obj.animation_data and action is not None:
            obj.animation_data.action = action
    bpy.context.view_layer.update()


def set_origin(obj: bpy.types.Object, origin: tuple[float, float, float]) -> None:
    saved = mute_actions([obj])
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    cursor = bpy.context.scene.cursor.location.copy()
    bpy.context.scene.cursor.location = origin
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.context.scene.cursor.location = cursor
    obj.select_set(False)
    restore_actions(saved)


def add_empty(name: str, location: tuple[float, float, float], collection: bpy.types.Collection) -> bpy.types.Object:
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "ARROWS"
    empty.empty_display_size = 0.25
    empty.location = location
    collection.objects.link(empty)
    return empty


def parent_keep(child: bpy.types.Object, parent: bpy.types.Object) -> None:
    # Parent in the authored rest pose. The scene frame is 100, where gear is retracted.
    saved = mute_actions([child, parent])
    child.parent = parent
    child.matrix_parent_inverse = parent.matrix_world.inverted()
    restore_actions(saved)


def box_mesh(name: str, center: tuple[float, float, float], size: tuple[float, float, float], material: bpy.types.Material, collection: bpy.types.Collection) -> bpy.types.Object:
    hx, hy, hz = size[0] / 2.0, size[1] / 2.0, size[2] / 2.0
    cx, cy, cz = center
    verts = [
        (cx - hx, cy - hy, cz - hz),
        (cx + hx, cy - hy, cz - hz),
        (cx + hx, cy + hy, cz - hz),
        (cx - hx, cy + hy, cz - hz),
        (cx - hx, cy - hy, cz + hz),
        (cx + hx, cy - hy, cz + hz),
        (cx + hx, cy + hy, cz + hz),
        (cx - hx, cy + hy, cz + hz),
    ]
    faces = [
        (0, 1, 2, 3),
        (4, 7, 6, 5),
        (0, 4, 5, 1),
        (1, 5, 6, 2),
        (2, 6, 7, 3),
        (3, 7, 4, 0),
    ]
    return mesh_object(name, verts, faces, material, collection)


def cylinder_mesh(
    name: str,
    start: tuple[float, float, float],
    end: tuple[float, float, float],
    radius: float,
    segments: int,
    material: bpy.types.Material,
    collection: bpy.types.Collection,
) -> bpy.types.Object:
    axis = Vector(end) - Vector(start)
    length = axis.length
    if length < 1e-6:
        raise RuntimeError(f"Cylinder {name} has zero length")
    direction = axis.normalized()
    up = Vector((0.0, 0.0, 1.0))
    if abs(direction.dot(up)) > 0.95:
        up = Vector((0.0, 1.0, 0.0))
    side = direction.cross(up).normalized()
    up2 = side.cross(direction).normalized()
    verts: list[tuple[float, float, float]] = []
    for point in (Vector(start), Vector(end)):
        for index in range(segments):
            angle = 2.0 * math.pi * index / segments
            offset = side * (math.cos(angle) * radius) + up2 * (math.sin(angle) * radius)
            verts.append(tuple(point + offset))
    faces: list[tuple[int, ...]] = []
    for index in range(segments):
        nxt = (index + 1) % segments
        faces.append((index, nxt, segments + nxt, segments + index))
    faces.append(tuple(range(segments - 1, -1, -1)))
    faces.append(tuple(range(segments, segments * 2)))
    return mesh_object(name, verts, faces, material, collection)


def loft_rings(name: str, rings: list[list[tuple[float, float, float]]], material: bpy.types.Material, collection: bpy.types.Collection, cap: bool = True) -> bpy.types.Object:
    verts: list[tuple[float, float, float]] = []
    counts = []
    for ring in rings:
        counts.append(len(ring))
        verts.extend(ring)
    if len(set(counts)) != 1:
        raise RuntimeError(f"{name} rings have different vertex counts")
    count = counts[0]
    faces: list[tuple[int, ...]] = []
    for ring_index in range(len(rings) - 1):
        base = ring_index * count
        nxt = (ring_index + 1) * count
        for index in range(count):
            j = (index + 1) % count
            faces.append((base + index, base + j, nxt + j, nxt + index))
    if cap:
        faces.append(tuple(range(count - 1, -1, -1)))
        last = (len(rings) - 1) * count
        faces.append(tuple(range(last, last + count)))
    return mesh_object(name, verts, faces, material, collection)


def ring(x: float, half_w: float, z_bot: float, z_top: float, segments: int, y_shift: float = 0.0) -> list[tuple[float, float, float]]:
    points = []
    mid = (z_bot + z_top) / 2.0
    half_h = max((z_top - z_bot) / 2.0, 0.02)
    for index in range(segments):
        angle = 2.0 * math.pi * index / segments
        # Wider than tall, with a flatter belly.
        y = math.cos(angle) * half_w
        z = math.sin(angle) * half_h
        if z < 0.0:
            z *= 0.82
        points.append((x, y + y_shift, mid + z))
    return points


def fuselage_stations(detail: int) -> list[tuple[float, float, float, float]]:
    # x, half width, belly z, crown z. Super Hornet is longer and wider than the legacy Hornet.
    stations = [
        (NOSE_X, 0.04, 0.18, 0.28),
        (8.55, 0.28, -0.02, 0.42),
        (7.70, 0.48, -0.18, 0.62),
        (6.90, 0.62, -0.28, 0.78),
        (6.10, 0.72, -0.34, 1.18),
        (5.20, 0.78, -0.38, 1.28),
        (4.20, 0.92, -0.42, 1.05),
        (2.80, 1.18, -0.55, 0.92),
        (1.20, 1.28, -0.62, 0.86),
        (-0.40, 1.32, -0.66, 0.82),
        (-2.20, 1.22, -0.62, 0.78),
        (-4.20, 1.05, -0.52, 0.72),
        (-6.20, 0.92, -0.42, 0.64),
        (-7.60, 0.78, -0.28, 0.52),
        (-8.55, 0.62, -0.16, 0.40),
        (TAIL_X + 0.05, 0.48, -0.08, 0.28),
    ]
    if detail >= 2:
        return stations
    if detail == 1:
        return stations[::2] + [stations[-1]]
    return [stations[0], stations[3], stations[6], stations[9], stations[12], stations[-1]]


def build_fuselage(material: bpy.types.Material, collection: bpy.types.Collection, detail: int, prefix: str) -> bpy.types.Object:
    segments = 16 if detail >= 2 else 10 if detail == 1 else 6
    rings = [ring(x, half_w, z_bot, z_top, segments) for x, half_w, z_bot, z_top in fuselage_stations(detail)]
    return loft_rings(f"{prefix}Fuselage", rings, material, collection)


def wing_outline(side: float, folded: bool = False) -> dict[str, tuple[float, float, float]]:
    # side = -1 left, +1 right. Fold hinge is outboard of the dogtooth.
    root_le = (1.15, side * 1.55, 0.18)
    root_te = (-2.55, side * 1.70, 0.10)
    dog_le = (-0.15, side * 4.15, 0.16)
    hinge_le = (-0.85, side * 5.05, 0.14)
    hinge_te = (-2.35, side * 5.15, 0.10)
    tip_le = (-1.55, side * HALF_SPAN, 0.12)
    tip_te = (-2.55, side * HALF_SPAN, 0.10)
    if folded:
        # Folded pose is applied by animation. The mesh stays in the spread pose.
        pass
    return {
        "root_le": root_le,
        "root_te": root_te,
        "dog_le": dog_le,
        "hinge_le": hinge_le,
        "hinge_te": hinge_te,
        "tip_le": tip_le,
        "tip_te": tip_te,
    }


def panel(name: str, corners: list[tuple[float, float, float]], thickness: float, material: bpy.types.Material, collection: bpy.types.Collection) -> bpy.types.Object:
    top = [(x, y, z + thickness / 2.0) for x, y, z in corners]
    bot = [(x, y, z - thickness / 2.0) for x, y, z in corners]
    verts = top + bot
    n = len(corners)
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    for index in range(n):
        nxt = (index + 1) % n
        faces.append((index, nxt, n + nxt, n + index))
    return mesh_object(name, verts, faces, material, collection)


def build_lex(side: float, material: bpy.types.Material, collection: bpy.types.Collection, prefix: str) -> bpy.types.Object:
    label = "L" if side < 0 else "R"
    corners = [
        (4.35, side * 0.70, 0.42),
        (1.20, side * 1.55, 0.22),
        (-0.40, side * 1.85, 0.18),
        (2.40, side * 0.85, 0.36),
    ]
    return panel(f"{prefix}LEX_{label}", corners, 0.08, material, collection)


def build_wing(side: float, material: bpy.types.Material, collection: bpy.types.Collection, prefix: str, detail: int) -> dict[str, bpy.types.Object]:
    label = "L" if side < 0 else "R"
    outline = wing_outline(side)
    inner = panel(
        f"{prefix}Wing_{label}",
        [outline["root_le"], outline["dog_le"], outline["hinge_le"], outline["hinge_te"], outline["root_te"]],
        0.16 if detail else 0.12,
        material,
        collection,
    )
    outer = panel(
        f"{prefix}OuterWing_{label}",
        [outline["hinge_le"], outline["tip_le"], outline["tip_te"], outline["hinge_te"]],
        0.12,
        material,
        collection,
    )
    # Leading-edge flap along the inner wing.
    lef = panel(
        f"{prefix}LEF_{label}",
        [
            (outline["root_le"][0] + 0.02, outline["root_le"][1], outline["root_le"][2]),
            (outline["dog_le"][0] + 0.02, outline["dog_le"][1], outline["dog_le"][2]),
            (outline["dog_le"][0] - 0.28, outline["dog_le"][1], outline["dog_le"][2] - 0.01),
            (outline["root_le"][0] - 0.32, outline["root_le"][1], outline["root_le"][2] - 0.01),
        ],
        0.05,
        material,
        collection,
    )
    flap = panel(
        f"{prefix}Flap_{label}",
        [
            (-2.15, side * 1.85, 0.08),
            (-2.55, side * 1.70, 0.08),
            (-2.70, side * 4.55, 0.08),
            (-2.25, side * 4.70, 0.08),
        ],
        0.05,
        material,
        collection,
    )
    aileron = panel(
        f"{prefix}Aileron_{label}",
        [
            (-2.20, side * 5.20, 0.08),
            (-2.55, side * 5.15, 0.08),
            (-2.70, side * 6.55, 0.08),
            (-2.30, side * 6.60, 0.08),
        ],
        0.045,
        material,
        collection,
    )
    spoiler = panel(
        f"{prefix}LEXSpoiler_{label}",
        [
            (1.55, side * 0.95, 0.48),
            (0.55, side * 1.35, 0.40),
            (0.35, side * 1.15, 0.40),
            (1.35, side * 0.82, 0.48),
        ],
        0.03,
        material,
        collection,
    )
    return {"wing": inner, "outer": outer, "lef": lef, "flap": flap, "aileron": aileron, "spoiler": spoiler, "outline": outline}


def build_intake(side: float, material: bpy.types.Material, collection: bpy.types.Collection, prefix: str) -> bpy.types.Object:
    label = "L" if side < 0 else "R"
    # Rectangular caret intake, canted slightly outboard.
    y0 = side * 0.95
    y1 = side * 1.55
    corners_front = [
        (2.55, y0, -0.15),
        (2.55, y1, -0.22),
        (2.55, y1, -0.78),
        (2.55, y0, -0.70),
    ]
    corners_back = [
        (0.40, y0 + side * 0.05, -0.10),
        (0.40, y1 + side * 0.08, -0.16),
        (0.40, y1 + side * 0.08, -0.68),
        (0.40, y0 + side * 0.05, -0.62),
    ]
    return loft_rings(f"{prefix}Intake_{label}", [corners_front, corners_back], material, collection)


def build_tail(side: float, material: bpy.types.Material, collection: bpy.types.Collection, prefix: str) -> dict[str, bpy.types.Object]:
    label = "L" if side < 0 else "R"
    cant = math.radians(20.0)
    # Fin root and tip, canted outboard.
    root_le = (-5.55, side * 0.72, 0.55)
    root_te = (-7.55, side * 0.78, 0.50)
    tip_le = (-6.35, side * (0.72 + math.sin(cant) * 2.15), 0.55 + math.cos(cant) * 2.15)
    tip_te = (-7.85, side * (0.78 + math.sin(cant) * 2.05), 0.50 + math.cos(cant) * 2.05)
    # Keep the fin tip inside the 4.88 m height.
    tip_le = (tip_le[0], tip_le[1], min(tip_le[2], TAIL_TOP_Z - 0.02))
    tip_te = (tip_te[0], tip_te[1], min(tip_te[2], TAIL_TOP_Z - 0.08))
    fin = panel(f"{prefix}Fin_{label}", [root_le, tip_le, tip_te, root_te], 0.08, material, collection)
    rudder = panel(
        f"{prefix}Rudder_{label}",
        [
            (-7.35, side * 0.80, 0.62),
            (-7.70, tip_te[1] * 0.92, tip_te[2] - 0.15),
            (-8.05, tip_te[1] * 0.95, tip_te[2] - 0.28),
            (-7.70, side * 0.84, 0.55),
        ],
        0.04,
        material,
        collection,
    )
    stab = panel(
        f"{prefix}Stab_{label}",
        [
            (-6.55, side * 0.70, 0.22),
            (-7.15, side * 2.55, 0.18),
            (-8.35, side * 2.45, 0.16),
            (-8.15, side * 0.78, 0.20),
        ],
        0.07,
        material,
        collection,
    )
    return {"fin": fin, "rudder": rudder, "stab": stab}


def build_canopy(material: bpy.types.Material, collection: bpy.types.Collection, prefix: str, detail: int) -> bpy.types.Object:
    segments = 12 if detail >= 2 else 8 if detail == 1 else 6
    stations = [
        (7.15, 0.18, 0.72, 0.86),
        (6.70, 0.42, 0.70, 1.22),
        (6.15, 0.48, 0.68, 1.38),
        (5.55, 0.46, 0.66, 1.32),
        (5.05, 0.40, 0.64, 1.05),
        (4.70, 0.28, 0.62, 0.82),
    ]
    if detail == 0:
        stations = [stations[0], stations[2], stations[-1]]
    rings = []
    for x, half_w, z_bot, z_top in stations:
        rings.append(ring(x, half_w, z_bot, z_top, segments))
    return loft_rings(f"{prefix}Canopy", rings, material, collection)


def build_nozzle(side: float, material: bpy.types.Material, glow: bpy.types.Material, collection: bpy.types.Collection, prefix: str, segments: int) -> dict[str, bpy.types.Object]:
    label = "L" if side < 0 else "R"
    y = side * 0.52
    nozzle = cylinder_mesh(
        f"{prefix}Nozzle_{label}",
        (-8.35, y, 0.12),
        (-8.95, y, 0.10),
        0.38,
        segments,
        material,
        collection,
    )
    flame = cylinder_mesh(
        f"{prefix}Burner_{label}",
        (-8.95, y, 0.10),
        (-9.12, y, 0.08),
        0.22,
        max(segments - 2, 6),
        glow,
        collection,
    )
    return {"nozzle": nozzle, "burner": flame}


def build_gear(material: bpy.types.Material, dark: bpy.types.Material, collection: bpy.types.Collection, prefix: str, segments: int) -> dict[str, bpy.types.Object]:
    nose_axle_z = GROUND_Z + 0.28
    main_axle_z = GROUND_Z + 0.38
    nose = cylinder_mesh(f"{prefix}NoseStrut", (5.40, 0.0, -0.35), (5.40, 0.0, nose_axle_z), 0.07, segments, material, collection)
    nose_wheel = cylinder_mesh(
        f"{prefix}NoseWheel",
        (5.40, -0.09, nose_axle_z),
        (5.40, 0.09, nose_axle_z),
        0.28,
        segments,
        dark,
        collection,
    )
    launch = box_mesh(f"{prefix}LaunchBar", (5.85, 0.0, nose_axle_z - 0.05), (0.85, 0.08, 0.06), material, collection)
    parts = {"nose": nose, "nose_wheel": nose_wheel, "launch": launch}
    for side, label in ((-1.0, "L"), (1.0, "R")):
        strut = cylinder_mesh(
            f"{prefix}MainStrut_{label}",
            (-0.85, side * 1.15, -0.45),
            (-0.85, side * 1.70, main_axle_z),
            0.08,
            segments,
            material,
            collection,
        )
        wheel = cylinder_mesh(
            f"{prefix}MainWheel_{label}",
            (-0.85, side * 1.58, main_axle_z),
            (-0.85, side * 1.82, main_axle_z),
            0.38,
            segments,
            dark,
            collection,
        )
        door = box_mesh(
            f"{prefix}GearDoor_{label}",
            (-0.55, side * 1.05, -0.55),
            (1.15, 0.04, 0.55),
            material,
            collection,
        )
        parts[f"main_{label}"] = strut
        parts[f"wheel_{label}"] = wheel
        parts[f"door_{label}"] = door
    nose_door = box_mesh(f"{prefix}NoseDoor", (5.15, 0.0, -0.42), (0.95, 0.42, 0.04), material, collection)
    parts["nose_door"] = nose_door
    return parts


def build_details(material: bpy.types.Material, collection: bpy.types.Collection, prefix: str) -> dict[str, bpy.types.Object]:
    hook = box_mesh(f"{prefix}Hook", (-7.55, 0.0, -0.55), (1.70, 0.08, 0.08), material, collection)
    probe = cylinder_mesh(f"{prefix}Probe", (7.35, 0.42, 0.35), (8.15, 0.55, 0.42), 0.035, 8, material, collection)
    pizza_l = box_mesh(f"{prefix}Pizza_L", (7.55, -0.42, 0.28), (0.42, 0.08, 0.16), material, collection)
    pizza_r = box_mesh(f"{prefix}Pizza_R", (7.55, 0.42, 0.28), (0.42, 0.08, 0.16), material, collection)
    brake = panel(
        f"{prefix}Speedbrake",
        [(-4.55, -0.42, 0.78), (-4.55, 0.42, 0.78), (-5.85, 0.38, 0.74), (-5.85, -0.38, 0.74)],
        0.04,
        material,
        collection,
    )
    gun = cylinder_mesh(f"{prefix}Gun", (7.05, -0.28, 0.15), (7.55, -0.28, 0.18), 0.05, 8, material, collection)
    return {"hook": hook, "probe": probe, "pizza_l": pizza_l, "pizza_r": pizza_r, "brake": brake, "gun": gun}


def animate_rotation(obj: bpy.types.Object, argument: int, label: str, keys: list[tuple[int, tuple[float, float, float]]]) -> None:
    obj.rotation_mode = "XYZ"
    if obj.animation_data is None:
        obj.animation_data_create()
    action = bpy.data.actions.new(f"{argument}_{label}")
    obj.animation_data.action = action
    for frame, degrees in keys:
        obj.rotation_euler = Euler(tuple(math.radians(value) for value in degrees), "XYZ")
        obj.keyframe_insert(data_path="rotation_euler", frame=frame)
    for curve in action.fcurves:
        for point in curve.keyframe_points:
            point.interpolation = "LINEAR"
    obj.rotation_euler = Euler((0.0, 0.0, 0.0), "XYZ")


def animate_scale(obj: bpy.types.Object, argument: int, label: str, keys: list[tuple[int, float]]) -> None:
    if obj.animation_data is None:
        obj.animation_data_create()
    action = bpy.data.actions.new(f"{argument}_{label}")
    obj.animation_data.action = action
    for frame, scale in keys:
        obj.scale = (scale, scale, scale)
        obj.keyframe_insert(data_path="scale", frame=frame)
    for curve in action.fcurves:
        for point in curve.keyframe_points:
            point.interpolation = "LINEAR"
    obj.scale = (1.0, 1.0, 1.0)


def hinge(mesh: bpy.types.Object, name: str, location: tuple[float, float, float], collection: bpy.types.Collection) -> bpy.types.Object:
    # Mesh vertices are authored in world space, so the origin must move to the hinge
    # before parenting. Otherwise the part swings around the world origin.
    set_origin(mesh, location)
    empty = add_empty(name, location, collection)
    parent_keep(mesh, empty)
    return empty


def add_connector(name: str, location: tuple[float, float, float], collection: bpy.types.Collection) -> bpy.types.Object:
    empty = add_empty(name, location, collection)
    empty.EDMProps.SPECIAL_TYPE = "CONNECTOR"
    return empty


def add_box_helper(name: str, center: tuple[float, float, float], size: tuple[float, float, float], special: str) -> None:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.EDMProps.SPECIAL_TYPE = special
    obj.display_type = "WIRE"


def add_collision(name: str, center: tuple[float, float, float], size: tuple[float, float, float], collection: bpy.types.Collection) -> None:
    obj = box_mesh(name, center, size, bpy.data.materials[0] if bpy.data.materials else make_material("Collision", None), collection)
    obj.EDMProps.SPECIAL_TYPE = "COLLISION_SHELL"
    obj.display_type = "WIRE"


def pylon_points() -> list[tuple[str, tuple[float, float, float]]]:
    # Blender coordinates. Station 6 is the centerline.
    return [
        ("Pylon1", (-1.55, -HALF_SPAN + 0.05, -0.05)),
        ("Pylon2", (-1.15, -5.55, -0.28)),
        ("Pylon3", (-0.85, -4.15, -0.38)),
        ("Pylon4", (-0.55, -2.85, -0.48)),
        ("Pylon5", (0.15, -1.15, -0.72)),
        ("Pylon6", (-0.20, 0.00, -0.85)),
        ("Pylon7", (0.15, 1.15, -0.72)),
        ("Pylon8", (-0.55, 2.85, -0.48)),
        ("Pylon9", (-0.85, 4.15, -0.38)),
        ("Pylon10", (-1.15, 5.55, -0.28)),
        ("Pylon11", (-1.55, HALF_SPAN - 0.05, -0.05)),
    ]


def build_lod(detail: int, collection: bpy.types.Collection, grey: bpy.types.Material, dark: bpy.types.Material, canopy_mat: bpy.types.Material, glow: bpy.types.Material, animate: bool) -> None:
    prefix = f"L{detail}_"
    segments = 12 if detail >= 2 else 8 if detail == 1 else 6
    build_fuselage(grey, collection, detail, prefix)
    build_canopy(canopy_mat, collection, prefix, detail)
    details = build_details(grey, collection, prefix) if detail >= 1 else {}
    gear = build_gear(grey, dark, collection, prefix, segments) if detail >= 1 else {}
    nozzles = {}
    wings = {}
    tails = {}
    for side in (-1.0, 1.0):
        build_lex(side, grey, collection, prefix)
        build_intake(side, grey, collection, prefix)
        wings[side] = build_wing(side, grey, collection, prefix, detail)
        tails[side] = build_tail(side, grey, collection, prefix)
        nozzles[side] = build_nozzle(side, dark, glow, collection, prefix, segments)

    if not animate:
        return

    # Gear: argument 0 is retracted, argument 1 is extended. Frame 100 is argument 0.
    if gear:
        nose_hinge = hinge(gear["nose"], f"{prefix}NoseGear", (5.40, 0.0, -0.35), collection)
        animate_rotation(nose_hinge, 0, f"{prefix}nose_gear", [(100, (0.0, 95.0, 0.0)), (150, (0.0, 45.0, 0.0)), (200, (0.0, 0.0, 0.0))])
        set_origin(gear["nose_wheel"], (5.40, 0.0, -0.35))
        parent_keep(gear["nose_wheel"], nose_hinge)
        animate_rotation(gear["nose_wheel"], 2, f"{prefix}nose_steer", [(0, (0.0, 0.0, 30.0)), (100, (0.0, 0.0, 0.0)), (200, (0.0, 0.0, -30.0))])
        launch_hinge = hinge(gear["launch"], f"{prefix}LaunchBar", (5.40, 0.0, GROUND_Z + 0.22), collection)
        parent_keep(launch_hinge, nose_hinge)
        animate_rotation(launch_hinge, 85, f"{prefix}launch_bar", [(100, (0.0, -70.0, 0.0)), (200, (0.0, 0.0, 0.0))])

        right_hinge = hinge(gear["main_R"], f"{prefix}MainGear_R", (-0.85, 1.15, -0.45), collection)
        set_origin(gear["wheel_R"], (-0.85, 1.15, -0.45))
        parent_keep(gear["wheel_R"], right_hinge)
        animate_rotation(right_hinge, 3, f"{prefix}right_gear", [(100, (80.0, 0.0, 0.0)), (150, (35.0, 0.0, 0.0)), (200, (0.0, 0.0, 0.0))])
        left_hinge = hinge(gear["main_L"], f"{prefix}MainGear_L", (-0.85, -1.15, -0.45), collection)
        set_origin(gear["wheel_L"], (-0.85, -1.15, -0.45))
        parent_keep(gear["wheel_L"], left_hinge)
        animate_rotation(left_hinge, 5, f"{prefix}left_gear", [(100, (-80.0, 0.0, 0.0)), (150, (-35.0, 0.0, 0.0)), (200, (0.0, 0.0, 0.0))])

        compress_n = add_empty(f"{prefix}NoseCompress", (5.40, 0.0, -0.35), collection)
        animate_rotation(compress_n, 1, "nose_compress", [(100, (0.0, 0.0, 0.0)), (200, (4.0, 0.0, 0.0))])
        compress_r = add_empty(f"{prefix}RightCompress", (-0.85, 1.15, -0.45), collection)
        animate_rotation(compress_r, 4, "right_compress", [(100, (0.0, 0.0, 0.0)), (200, (3.0, 0.0, 0.0))])
        compress_l = add_empty(f"{prefix}LeftCompress", (-0.85, -1.15, -0.45), collection)
        animate_rotation(compress_l, 6, "left_compress", [(100, (0.0, 0.0, 0.0)), (200, (3.0, 0.0, 0.0))])

        door_r = hinge(gear["door_R"], f"{prefix}Door_R", (-0.55, 0.85, -0.35), collection)
        animate_rotation(door_r, 3, "right_door", [(100, (0.0, 0.0, -75.0)), (200, (0.0, 0.0, 0.0))])
        door_l = hinge(gear["door_L"], f"{prefix}Door_L", (-0.55, -0.85, -0.35), collection)
        animate_rotation(door_l, 5, "left_door", [(100, (0.0, 0.0, 75.0)), (200, (0.0, 0.0, 0.0))])
        door_n = hinge(gear["nose_door"], f"{prefix}NoseDoor", (5.55, 0.0, -0.30), collection)
        animate_rotation(door_n, 0, "nose_door", [(100, (0.0, 80.0, 0.0)), (200, (0.0, 0.0, 0.0))])

    for side, flap_arg, ail_arg, lef_arg, fold_arg, rud_arg, stab_arg, noz_arg, ab_arg, spoil_arg in (
        (1.0, 9, 11, 13, 8, 17, 15, 89, 28, 120),
        (-1.0, 10, 12, 14, 8, 18, 16, 90, 29, 123),
    ):
        label = "R" if side > 0 else "L"
        wing = wings[side]
        flap_hinge = hinge(wing["flap"], f"{prefix}FlapHinge_{label}", (-2.20, side * 3.1, 0.08), collection)
        animate_rotation(flap_hinge, flap_arg, f"{prefix}flap_{label}", [(100, (0.0, 0.0, 0.0)), (200, (0.0, 32.0, 0.0))])
        ail_hinge = hinge(wing["aileron"], f"{prefix}AilHinge_{label}", (-2.25, side * 5.8, 0.08), collection)
        animate_rotation(ail_hinge, ail_arg, f"{prefix}aileron_{label}", [(0, (0.0, 25.0, 0.0)), (100, (0.0, 0.0, 0.0)), (200, (0.0, -25.0, 0.0))])
        lef_hinge = hinge(wing["lef"], f"{prefix}LEFHinge_{label}", (0.4, side * 2.6, 0.18), collection)
        animate_rotation(lef_hinge, lef_arg, f"{prefix}lef_{label}", [(100, (0.0, 0.0, 0.0)), (200, (0.0, -28.0, 0.0))])
        fold_hinge = hinge(wing["outer"], f"{prefix}Fold_{label}", (-1.4, side * 5.05, 0.12), collection)
        parent_keep(ail_hinge, fold_hinge)
        animate_rotation(fold_hinge, fold_arg, f"{prefix}fold_{label}", [(100, (0.0, 0.0, 0.0)), (200, (side * -110.0, 0.0, 0.0))])
        spoil_hinge = hinge(wing["spoiler"], f"{prefix}Spoiler_{label}", (1.1, side * 1.05, 0.46), collection)
        animate_rotation(spoil_hinge, spoil_arg, f"spoiler_{label}", [(100, (0.0, 0.0, 0.0)), (200, (0.0, -35.0, 0.0))])

        tail = tails[side]
        rud_hinge = hinge(tail["rudder"], f"{prefix}Rudder_{label}", (-7.45, side * 0.85, 1.2), collection)
        animate_rotation(rud_hinge, rud_arg, f"rudder_{label}", [(0, (0.0, 0.0, -25.0)), (100, (0.0, 0.0, 0.0)), (200, (0.0, 0.0, 25.0))])
        stab_hinge = hinge(tail["stab"], f"{prefix}Stab_{label}", (-7.35, side * 1.4, 0.20), collection)
        animate_rotation(stab_hinge, stab_arg, f"stab_{label}", [(0, (0.0, -20.0, 0.0)), (100, (0.0, 0.0, 0.0)), (200, (0.0, 20.0, 0.0))])

        noz = nozzles[side]
        noz_hinge = hinge(noz["nozzle"], f"{prefix}NozzleHinge_{label}", (-8.40, side * 0.52, 0.12), collection)
        animate_scale(noz_hinge, noz_arg, f"nozzle_{label}", [(100, 0.82), (200, 1.0)])
        parent_keep(noz["burner"], noz_hinge)
        burner_hinge = hinge(noz["burner"], f"{prefix}BurnerHinge_{label}", (-9.10, side * 0.52, 0.10), collection)
        animate_scale(burner_hinge, ab_arg, f"burner_{label}", [(100, 0.05), (200, 1.0)])

    canopy = bpy.data.objects.get(f"{prefix}Canopy")
    if canopy is not None:
        canopy_hinge = hinge(canopy, f"{prefix}CanopyHinge", (4.70, 0.0, 0.70), collection)
        animate_rotation(canopy_hinge, 38, "canopy", [(100, (0.0, 0.0, 0.0)), (190, (0.0, -45.0, 0.0)), (200, (0.0, -45.0, 0.0))])

    if details:
        hook_hinge = hinge(details["hook"], f"{prefix}HookHinge", (-6.75, 0.0, -0.35), collection)
        animate_rotation(hook_hinge, 25, "hook", [(100, (0.0, -70.0, 0.0)), (200, (0.0, 0.0, 0.0))])
        brake_hinge = hinge(details["brake"], f"{prefix}Speedbrake", (-4.55, 0.0, 0.78), collection)
        animate_rotation(brake_hinge, 21, "speedbrake", [(100, (0.0, 0.0, 0.0)), (200, (0.0, -50.0, 0.0))])
        probe_hinge = hinge(details["probe"], f"{prefix}ProbeHinge", (7.35, 0.42, 0.35), collection)
        animate_rotation(probe_hinge, 39, "probe", [(100, (0.0, 0.0, 70.0)), (200, (0.0, 0.0, 0.0))])


def triangle_count(collection: bpy.types.Collection) -> int:
    total = 0
    for obj in collection.objects:
        if obj.type != "MESH":
            continue
        if obj.EDMProps.SPECIAL_TYPE in ("COLLISION_SHELL", "BOUNDING_BOX", "USER_BOX"):
            continue
        mesh = obj.data
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
    return total


def lod_bounds(collection: bpy.types.Collection) -> tuple[float, float, float]:
    # Measure the authored rest pose: gear down, wings spread, canopy closed.
    restored = []
    for obj in collection.objects:
        action = obj.animation_data.action if obj.animation_data else None
        restored.append((obj, action))
        if obj.animation_data:
            obj.animation_data.action = None
        obj.rotation_euler = (0.0, 0.0, 0.0)
        obj.scale = (1.0, 1.0, 1.0)
    bpy.context.view_layer.update()
    xs, ys, zs = [], [], []
    for obj in collection.objects:
        if obj.type != "MESH":
            continue
        for vertex in obj.data.vertices:
            world = obj.matrix_world @ vertex.co
            xs.append(world.x)
            ys.append(world.y)
            zs.append(world.z)
    for obj, action in restored:
        if obj.animation_data and action is not None:
            obj.animation_data.action = action
    bpy.context.view_layer.update()
    return (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))


def export_edm(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    result = bpy.ops.edm.export(filepath=str(path))
    if "FINISHED" not in result:
        raise RuntimeError(f"EDM export failed for {path}: {result}")
    if not path.is_file() or path.stat().st_size < 64:
        raise RuntimeError(f"EDM export wrote no usable file: {path}")


def build_crush() -> None:
    clear_scene()
    texture = ROOT / "mod" / "FA-18E" / "Textures" / "FA18E_grey.dds"
    grey = make_material("FA18E_Grey", texture)
    collection = new_collection("LOD_0_200")
    box_mesh("CrushFuselage", (-0.4, 0.0, 0.1), (8.5, 2.2, 1.1), grey, collection)
    box_mesh("CrushWing", (-0.8, 0.0, 0.0), (3.2, 7.5, 0.25), grey, collection)
    add_collision("FUSELAGE_BOTTOM", (0.0, 0.0, 0.0), (9.0, 8.0, 1.6), collection)


def main() -> None:
    args = argv_after_dash()
    if not args:
        raise SystemExit("Pass the EDM exporter zip path after --")
    zip_path = Path(args[0])
    if not zip_path.is_file():
        raise SystemExit(f"Exporter zip not found: {zip_path}")

    enable_exporter(zip_path)
    clear_scene()

    texture = ROOT / "mod" / "FA-18E" / "Textures" / "FA18E_grey.dds"
    grey = make_material("FA18E_Grey", texture)
    dark = make_material("FA18E_Dark", None, (0.12, 0.12, 0.13))
    canopy_mat = make_canopy_material("FA18E_Canopy")
    glow = make_material("FA18E_Burner", None, (0.85, 0.35, 0.08))

    lod0 = new_collection("LOD_0_80")
    lod1 = new_collection("LOD_1_300")
    lod2 = new_collection("LOD_2_1500")
    collision = new_collection("Collision")

    build_lod(2, lod0, grey, dark, canopy_mat, glow, animate=True)
    build_lod(1, lod1, grey, dark, canopy_mat, glow, animate=True)
    build_lod(0, lod2, grey, dark, canopy_mat, glow, animate=False)

    for name, location in pylon_points():
        add_connector(name, location, lod0)
    add_connector("hook_point", (-8.15, 0.0, -0.85), lod0)
    add_connector("AIR_REFUELING_RECEPTACLE", (8.15, 0.55, 0.42), lod0)
    add_connector("CATAPULT", (5.95, 0.0, GROUND_Z + 0.15), lod0)
    add_connector("BANO_0", (-8.2, 0.0, 0.35), lod0)
    add_connector("BANO_1", (-1.6, -HALF_SPAN, 0.12), lod0)
    add_connector("BANO_2", (-1.6, HALF_SPAN, 0.12), lod0)
    add_connector("RED_BEACON", (-3.4, 0.0, 0.85), lod0)
    add_connector("MAIN_SPOT_PTR", (5.2, 0.0, -0.55), lod0)
    add_connector("Gun_point", (7.55, -0.28, 0.18), lod0)
    add_connector("AFTERBURN_001", (-9.1, -0.52, 0.10), lod0)
    add_connector("AFTERBURN_002", (-9.1, 0.52, 0.10), lod0)

    # Names must match Damage.lua cells. DCS logs "No property record" for any other shell name.
    add_collision("FUSELAGE_BOTTOM", (0.0, 0.0, 0.15), (LENGTH * 0.92, 2.5, 1.7), collision)
    add_collision("WING_L_IN", (-0.6, -SPAN / 4.0, 0.12), (3.6, SPAN / 2.0, 0.28), collision)
    add_collision("WING_R_IN", (-0.6, SPAN / 4.0, 0.12), (3.6, SPAN / 2.0, 0.28), collision)
    add_collision("TAIL_LEFT_SIDE", (-7.1, -0.7, 1.3), (2.4, 1.1, 2.4), collision)
    add_collision("TAIL_RIGHT_SIDE", (-7.1, 0.7, 1.3), (2.4, 1.1, 2.4), collision)

    add_box_helper("BoundingBox", (0.0, 0.0, 0.2), (LENGTH + 1.2, SPAN + 0.6, HEIGHT + 0.4), "BOUNDING_BOX")
    add_box_helper("UserBox", (0.0, 0.0, 0.15), (LENGTH, SPAN, HEIGHT), "USER_BOX")

    bpy.context.view_layer.update()
    length, span, height = lod_bounds(lod0)
    report = {
        "length_m": round(length, 3),
        "span_m": round(span, 3),
        "height_m": round(height, 3),
        "lod0_triangles": triangle_count(lod0),
        "lod1_triangles": triangle_count(lod1),
        "lod2_triangles": triangle_count(lod2),
        "connectors": sorted(obj.name for obj in lod0.objects if obj.type == "EMPTY" and obj.EDMProps.SPECIAL_TYPE == "CONNECTOR"),
        "actions": sorted(action.name for action in bpy.data.actions),
    }
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

    blend_path = ROOT / "assets_src" / "external" / "FA-18E.blend"
    blend_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    export_edm(ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E.edm")

    build_crush()
    export_edm(ROOT / "mod" / "FA-18E" / "Shapes" / "FA-18E-crush.edm")
    print("Exported Phase 02 external EDM files.")


if __name__ == "__main__":
    main()
