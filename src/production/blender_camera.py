"""Camera rig setup and per-scene motion presets."""
from __future__ import annotations


def look_at(obj, target) -> None:
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()


def create_camera(first_scene: dict):
    import bpy
    from mathutils import Vector

    bpy.ops.object.camera_add(location=(0, -12, 5))
    camera = bpy.context.object
    camera.name = "Rehn-Camera"
    camera.data.lens = float(first_scene.get("camera", {}).get("lens_mm", 45))
    look_at(camera, Vector((0, 0, 1.2)))
    bpy.context.scene.camera = camera
    return camera


def animate_camera(camera, scene_item: dict, start_frame: int, end_frame: int) -> None:
    from mathutils import Vector

    movement = scene_item.get("camera", {}).get("movement", "static").lower()
    base = Vector((0, -12, 5))
    target = Vector((0, 0, 1.2))
    offsets = {
        "slow-push-in": (Vector((0, -10.5, 4.4)), Vector((0, -12, 5))),
        "push-in": (Vector((0, -10.5, 4.4)), Vector((0, -12, 5))),
        "dolly-in": (Vector((0, -10.5, 4.4)), Vector((0, -12, 5))),
        "pull-out": (Vector((0, -13.5, 5.5)), Vector((0, -11, 4.6))),
        "pan-left": (Vector((1.2, -12, 5)), Vector((-1.2, -12, 5))),
        "pan-right": (Vector((-1.2, -12, 5)), Vector((1.2, -12, 5))),
        "tilt-up": (Vector((0, -12, 4.2)), Vector((0, -12, 5.8))),
        "tilt-down": (Vector((0, -12, 5.8)), Vector((0, -12, 4.2))),
    }
    first, last = offsets.get(movement, (base, base))
    camera.location = first
    look_at(camera, target)
    camera.keyframe_insert(data_path="location", frame=start_frame)
    camera.keyframe_insert(data_path="rotation_euler", frame=start_frame)
    camera.location = last
    look_at(camera, target)
    camera.keyframe_insert(data_path="location", frame=end_frame)
    camera.keyframe_insert(data_path="rotation_euler", frame=end_frame)
