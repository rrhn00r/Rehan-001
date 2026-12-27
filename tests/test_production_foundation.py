from __future__ import annotations
import ast
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.production.assemble_video import (
    build_ffmpeg_command, project_assets, srt_timestamp, write_srt
)
ROOT = Path(__file__).resolve().parents[1]


class ProductionFoundationTests(unittest.TestCase):
    def test_blender_script_is_valid_python_without_importing_blender(self):
        ast.parse((ROOT / "src/production/blender_scene.py").read_text(encoding="utf-8"))

    def test_ffmpeg_command_maps_voiceover_and_soft_subtitles(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"),
                                       Path("voice.wav"), Path("captions.srt"))
        self.assertIn("[1:a]asetpts=PTS-STARTPTS", command[command.index("-filter_complex") + 1])
        self.assertIn("[voice]", command)
        self.assertIn("2:s:0", command)
        self.assertIn("mov_text", command)
        self.assertIn("-n", command)

    def test_voiceover_timing_and_gain_are_applied(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"),
                                       Path("voice.wav"), voice_start_ms=1250,
                                       voice_end_ms=6250, voice_gain_db=-3)
        filter_value = command[command.index("-filter_complex") + 1]
        self.assertIn("atrim=duration=5.000", filter_value)
        self.assertIn("adelay=1250|1250", filter_value)
        self.assertIn("volume=-3dB", filter_value)
        self.assertIn("[voice]", command)

    def test_optional_video_audio_and_subtitle_mapping(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"),
                                       subtitles=Path("captions.srt"))
        self.assertIn("0:a?", command)
        self.assertIn("1:s:0", command)

    def test_srt_timestamp_and_generation(self):
        self.assertEqual(srt_timestamp(3_661_234), "01:01:01,234")
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "captions.srt"
            write_srt([{"id":"c1","start_ms":0,"end_ms":1500,"text":"Halo"}], destination)
            self.assertIn("00:00:00,000 --> 00:00:01,500", destination.read_text(encoding="utf-8"))

    def test_project_metadata_resolves_voiceover_relative_to_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            project_path = root / "project.json"
            project = json.loads((ROOT / "schemas" / "example-project.json").read_text(encoding="utf-8"))
            asset = root / "assets" / "voice.wav"
            asset.parent.mkdir(parents=True)
            asset.write_bytes(b"placeholder audio fixture")
            project["audio"]["tracks"] = [{
                "id": "narration",
                "kind": "voiceover",
                "start_ms": 0,
                "end_ms": 1000,
                "asset_path": "assets/voice.wav",
                "license_note": "Test fixture only"
            }]
            project_path.write_text(json.dumps(project), encoding="utf-8")
            voiceover, cues = project_assets(project_path)
            self.assertEqual(voiceover, asset.resolve())
            self.assertEqual(len(cues), 1)

    def test_output_is_configured_not_to_overwrite(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"))
        self.assertLess(command.index("-n"), command.index("-i"))
        self.assertEqual(command[-1], "final.mp4")


if __name__ == "__main__":
    unittest.main()
