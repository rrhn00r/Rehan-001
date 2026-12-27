"""Generate a basic Rehn 2.5D scene animation inside Blender.

Run with:
  blender --background --python src/production/blender_scene.py -- \
    --project schemas/example-project.json --output output/visual-only.mp4

This procedural starter is not a finished art-direction or quality guarantee.
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))


def _arguments() -> argparse.Namespace:
    raw = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Generate a basic Blender animation from Rehn project JSON.")
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args(raw)


def _material(name: str, hex_color: str):
    import bpy
    color = hex_color.lstrip("#")
    rgb = tuple(int(color[index:index + 2], 16) / 255 for index in (0, 2, 4))
    material = bpy.data.materials.new(name=name)
    material.diffuse_color = (*rgb, 1.0)
    return material


def _key_visibility(obj, start_frame: int, end_frame: int) -> None:
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=max(0, start_frame - 1))
    obj.hide_render = False
    obj.keyframe_insert(data_path="hide_render", frame=start_frame)
    obj.keyframe_insert(data_path="hide_render", frame=end_frame)
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=end_frame + 1)
    action = obj.animation_data.action if obj.animation_data else None
    if action:
        for curve in getattr(action, "fcurves", []):
            for point in curve.keyframe_points:
                point.interpolation = "CONSTANT"


def _look_at(obj, target) -> None:
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()


def build(project: dict, output_path: Path) -> None:
    import bpy
    from mathutils import Vector

    visual, render = project["visual"], project["render"]
    output_settings = project["project"]["output"]
    scenes = visual["scenes"]
    if not scenes:
        raise ValueError("visual.scenes tidak boleh kosong.")
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    palette = visual.get("palette") or ["#111111", "#FFFFFF", "#E53935", "#FBC02D"]
    materials = [_material(f"Rehn Palette {i}", color) for i, color in enumerate(palette)]
    dark = materials[0]
    light = materials[1] if len(materials) > 1 else dark
    accent = materials[2] if len(materials) > 2 else light
    if bpy.context.scene.world is None:
        bpy.context.scene.world = bpy.data.worlds.new("Rehn World")
    bpy.context.scene.world.color = (0.025, 0.025, 0.025)

    bpy.ops.object.camera_add(location=(0, -12, 5))
    camera = bpy.context.object
    camera.name = "Rehn Camera"
    first_lens = scenes[0].get("camera", {}).get("lens_mm", 45)
    camera.data.lens = first_lens
    _look_at(camera, Vector((0, 0, 1.2)))
    bpy.context.scene.camera = camera

    bpy.ops.object.light_add(type="AREA", location=(0, -5, 8))
    light_obj = bpy.context.object
    light_obj.data.energy = 1500
    light_obj.data.shape = "DISK"
    light_obj.data.size = 8
    _look_at(light_obj, Vector((0, 0, 0)))

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.05))
    floor = bpy.context.object
    floor.name = "Rehn Ground"
    floor.data.materials.append(dark)

    fps = int(output_settings["fps"])
    duration_frames = max(1, round(project["project"]["target_duration_ms"] * fps / 1000))
    for index, item in enumerate(scenes):
        start_frame = max(1, round(item["start_ms"] * fps / 1000) + 1)
        end_frame = max(start_frame, round(item["end_ms"] * fps / 1000))
        scene_material = materials[index % len(materials)]
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.8, 1.0))
        backdrop = bpy.context.object
        backdrop.name = f"Scene {item['id']} Backdrop"
        backdrop.scale = (5.5, 0.25, 3.2)
        backdrop.data.materials.append(scene_material)
        _key_visibility(backdrop, start_frame, end_frame)

        beat = item["beats"][0]
        bpy.ops.object.text_add(location=(-4.2, -0.15, 2.2), rotation=(math.radians(90), 0, 0))
        caption = bpy.context.object
        caption.name = f"Scene {item['id']} Caption"
        caption.data.body = beat["description"][:90]
        caption.data.size = 0.38
        caption.data.extrude = 0.002
        caption.data.materials.append(light if index % len(materials) == 0 else dark)
        _key_visibility(caption, start_frame, end_frame)

        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.55, location=(0, -0.5, 0.75))
        symbol = bpy.context.object
        symbol.name = f"Scene {item['id']} Abstract Symbol"
        symbol.scale = (1.0, 0.45, 1.0)
        symbol.data.materials.append(accent)
        _key_visibility(symbol, start_frame, end_frame)

        movement = item.get("camera", {}).get("movement", "").lower()
        if movement in {"slow-push-in", "push-in", "dolly-in"}:
            camera.keyframe_insert(data_path="location", frame=start_frame)
            camera.location.x = 0
            camera.location.y = -10.5
            camera.location.z = 4.4
            _look_at(camera, Vector((0, 0, 1.2)))
            camera.keyframe_insert(data_path="location", frame=end_frame)
            camera.location = (0, -12, 5)
            _look_at(camera, Vector((0, 0, 1.2)))
            camera.keyframe_insert(data_path="location", frame=end_frame + 1)

    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, duration_frames
    scene.render.fps = fps
    scene.render.resolution_x = int(render["resolution"]["width"])
    scene.render.resolution_y = int(render["resolution"]["height"])
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.audio_codec = "AAC"
    scene.render.filepath = str(output_path.resolve())
    scene.render.engine = "BLENDER_EEVEE_NEXT" if bpy.app.version >= (4, 2, 0) else "BLENDER_EEVEE"
    if render["engine"] == "blender-cycles":
        scene.render.engine = "CYCLES"
        scene.cycles.samples = int(render.get("samples", 32))
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "Standard"
    bpy.ops.render.render(animation=True)


def main() -> int:
    args = _arguments()
    from src.validation.runtime import resolve_output_path, validate_project_or_raise

    try:
        project_path = validate_project_or_raise(args.project, check_assets=True)
        output_path = resolve_output_path(args.output)
        project = json.loads(project_path.read_text(encoding="utf-8"))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        build(project, output_path)
    except Exception as exc:
        print(f"BLENDER GENERATION FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"BLENDER RENDER COMPLETED: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
