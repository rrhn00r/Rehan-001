"""Generate a procedural Rehn 2.5D scene animation inside Blender.

Run:
  blender --background --python src/production/blender_scene.py -- \
    --project schemas/example-project.json --output output/visual-only.mp4

The renderer is a reusable geometric foundation, not a finished art-direction
or factual reconstruction guarantee. Requires Blender installed locally.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))


def _arguments() -> argparse.Namespace:
    raw = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Generate a Rehn animation from project JSON.")
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args(raw)


def _key_visibility(obj, start_frame: int, end_frame: int) -> None:
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=max(1, start_frame - 1))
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


def _build_materials(palette: list[str]) -> dict:
    from src.production.blender_assets import create_material

    colors = palette or ["#111111", "#FFFFFF", "#E53935", "#FBC02D"]
    created = [create_material(f"Rehn-Palette-{index}", color)
               for index, color in enumerate(colors)]
    return {
        "dark": created[0],
        "light": created[1] if len(created) > 1 else created[0],
        "accent": created[2] if len(created) > 2 else created[-1],
        "mid": created[3] if len(created) > 3 else created[-1],
    }


def _clear_scene() -> None:
    import bpy
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def _configure_render(project: dict, output_path: Path) -> None:
    import bpy

    render = project["render"]
    output = project["project"]["output"]
    scene = bpy.context.scene
    scene.render.fps = int(output["fps"])
    scene.render.resolution_x = int(render["resolution"]["width"])
    scene.render.resolution_y = int(render["resolution"]["height"])
    scene.render.resolution_percentage = 100
    # Blender 5.0+ filters file_format choices by media_type.
    # Keep compatibility with Blender 4.x, where media_type is absent.
    if hasattr(scene.render.image_settings, "media_type"):
        scene.render.image_settings.media_type = "VIDEO"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.audio_codec = "AAC"
    scene.render.filepath = str(output_path)
    # Blender distributions expose different EEVEE identifiers.
    # Select an engine that actually exists in this Blender build.
    engine_property = scene.render.bl_rna.properties["engine"]
    available_engines = {item.identifier for item in engine_property.enum_items}
    if render["engine"] == "blender-cycles" and "CYCLES" in available_engines:
        scene.render.engine = "CYCLES"
        scene.cycles.samples = int(render.get("samples", 32))
    elif "BLENDER_EEVEE_NEXT" in available_engines:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    elif "BLENDER_EEVEE" in available_engines:
        scene.render.engine = "BLENDER_EEVEE"
    elif "BLENDER_WORKBENCH" in available_engines:
        scene.render.engine = "BLENDER_WORKBENCH"
    else:
        raise RuntimeError(f"No supported render engine found: {sorted(available_engines)}")
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "Standard"


def build(project: dict, output_path: Path) -> None:
    import bpy
    from mathutils import Vector
    from src.production.blender_assets import (
        create_beat_visual, create_environment, create_faceless_character,
    )
    from src.production.blender_camera import animate_camera, create_camera
    from src.production.blender_utils import beat_frame_ranges, caption_word, object_name

    visual = project["visual"]
    scenes = visual["scenes"]
    if not scenes:
        raise ValueError("visual.scenes tidak boleh kosong.")
    fps = int(project["project"]["output"]["fps"])
    duration_frames = max(1, round(project["project"]["target_duration_ms"] * fps / 1000))
    _clear_scene()
    materials = _build_materials(visual.get("palette", []))

    world = bpy.context.scene.world or bpy.data.worlds.new("Rehn-World")
    bpy.context.scene.world = world
    world.color = (0.025, 0.025, 0.025)
    camera = create_camera(scenes[0])

    bpy.ops.object.light_add(type="AREA", location=(0, -5, 8))
    key_light = bpy.context.object
    key_light.name = "Rehn-Key-Light"
    key_light.data.energy = 1500
    key_light.data.shape = "DISK"
    key_light.data.size = 8
    key_light.rotation_euler = (0.35, 0, 0)

    for scene_index, item in enumerate(scenes):
        scene_id = object_name(item["id"])
        start_frame = max(1, round(item["start_ms"] * fps / 1000) + 1)
        end_frame = max(start_frame, round(item["end_ms"] * fps / 1000))
        stage_objects = create_environment(scene_id, item.get("environment", ""), materials)
        for obj in stage_objects:
            _key_visibility(obj, start_frame, end_frame)

        characters = item.get("characters", [])
        for character_index, character in enumerate(characters):
            x = (character_index - (len(characters) - 1) / 2) * 1.7
            for part in create_faceless_character(
                object_name(scene_id, character), x, materials
            ):
                _key_visibility(part, start_frame, end_frame)

        for beat_index, (beat, beat_start, beat_end) in enumerate(
            beat_frame_ranges(item, fps)
        ):
            visual_obj = create_beat_visual(scene_id, beat, beat_index, materials)
            _key_visibility(visual_obj, beat_start, beat_end)
            visual_obj.location.z = 1.0
            visual_obj.keyframe_insert(data_path="location", frame=beat_start)
            visual_obj.location.z = 1.35
            visual_obj.keyframe_insert(data_path="location", frame=beat_start + 3)

            bpy.ops.object.text_add(
                location=(-4.5, -1.1, 2.65),
                rotation=(1.57079632679, 0, 0),
            )
            caption = bpy.context.object
            caption.name = object_name(scene_id, beat["id"], "Caption")
            caption.data.body = caption_word(beat["description"])
            caption.data.size = 0.72
            caption.data.extrude = 0.003
            caption.data.materials.append(materials["light"])
            _key_visibility(caption, beat_start, beat_end)

        animate_camera(camera, item, start_frame, end_frame)

    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, duration_frames
    _configure_render(project, output_path)
    scene.frame_set(1)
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
