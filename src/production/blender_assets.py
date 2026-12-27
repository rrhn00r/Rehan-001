"""Reusable low-poly objects and materials for Rehn Blender scenes."""
from __future__ import annotations


def create_material(name: str, hex_color: str):
    import bpy

    color = hex_color.lstrip("#")
    rgb = tuple(int(color[index:index + 2], 16) / 255 for index in (0, 2, 4))
    material = bpy.data.materials.new(name=name)
    material.diffuse_color = (*rgb, 1.0)
    return material


def create_environment(scene_id: str, environment: str, materials: dict):
    """Create a restrained low-poly stage; environment text remains metadata."""
    import bpy

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.06))
    floor = bpy.context.object
    floor.name = f"{scene_id}-Environment-Floor"
    floor.data.materials.append(materials["dark"])

    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.95, 1.45))
    wall = bpy.context.object
    wall.name = f"{scene_id}-Environment-Backdrop"
    wall.scale = (6.2, 0.3, 3.4)
    wall.data.materials.append(materials["dark"])
    bevel = wall.modifiers.new("Soft low-poly edges", "BEVEL")
    bevel.width = 0.12
    bevel.segments = 1
    wall.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")

    # Simple silhouettes provide depth without pretending to depict a real place.
    for index, x in enumerate((-4.4, 4.4)):
        bpy.ops.mesh.primitive_cone_add(
            vertices=5, radius1=0.7, radius2=0.15, depth=2.0,
            location=(x, 0.15, 0.95),
        )
        prop = bpy.context.object
        prop.name = f"{scene_id}-Environment-Shape-{index + 1}"
        prop.data.materials.append(materials["accent"] if index == 0 else materials["mid"])
    return [floor, wall]


def create_faceless_character(character_id: str, x: float, materials: dict):
    """Build a reusable bean-like character with no facial features."""
    import bpy

    parts = []
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=12, ring_count=8, radius=0.62, location=(x, -0.45, 0.86)
    )
    body = bpy.context.object
    body.name = f"{character_id}-Body"
    body.scale = (0.72, 0.48, 1.0)
    body.data.materials.append(materials["light"])
    parts.append(body)

    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=12, ring_count=8, radius=0.42, location=(x, -0.48, 1.72)
    )
    head = bpy.context.object
    head.name = f"{character_id}-Head"
    head.scale = (0.9, 0.8, 1.0)
    head.data.materials.append(materials["light"])
    parts.append(head)

    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=8, radius=0.09, depth=0.72,
            location=(x + side * 0.58, -0.43, 0.88),
        )
        arm = bpy.context.object
        arm.name = f"{character_id}-Arm-{side}"
        arm.rotation_euler[1] = side * 0.35
        arm.data.materials.append(materials["light"])
        parts.append(arm)
    return parts


def create_beat_visual(scene_id: str, beat: dict, index: int, materials: dict):
    """Create an abstract, non-literal visual token for one storyboard beat."""
    import bpy

    treatment = beat.get("treatment", "abstract")
    if treatment == "literal":
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.8, 1.0))
        obj = bpy.context.object
        obj.scale = (1.1, 0.25, 1.1)
        material = materials["light"]
    elif treatment == "reconstructed":
        bpy.ops.mesh.primitive_cone_add(
            vertices=6, radius1=0.8, radius2=0.2, depth=1.5,
            location=(0, -0.85, 1.0),
        )
        obj = bpy.context.object
        material = materials["accent"]
    else:
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=1, radius=0.82, location=(0, -0.85, 1.05)
        )
        obj = bpy.context.object
        material = materials["accent"] if index % 2 == 0 else materials["mid"]
    obj.name = f"{scene_id}-{beat['id']}-Visual"
    obj.data.materials.append(material)
    return obj
