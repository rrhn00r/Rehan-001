from __future__ import annotations
import ast
import unittest
from pathlib import Path
from src.production.assemble_video import build_ffmpeg_command
ROOT = Path(__file__).resolve().parents[1]

class ProductionFoundationTests(unittest.TestCase):
    def test_blender_script_is_valid_python_without_importing_blender(self):
        ast.parse((ROOT / "src/production/blender_scene.py").read_text(encoding="utf-8"))

    def test_ffmpeg_command_maps_voiceover_and_soft_subtitles(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"), Path("voice.wav"), Path("captions.srt"))
        self.assertIn("1:a:0", command)
        self.assertIn("2:s:0", command)
        self.assertIn("mov_text", command)
        self.assertIn("-n", command)

    def test_ffmpeg_command_preserves_optional_input_audio_without_voiceover(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"), subtitles=Path("captions.srt"))
        self.assertIn("0:a?", command)
        self.assertIn("1:s:0", command)

    def test_ffmpeg_command_never_overwrites_output(self):
        command = build_ffmpeg_command("ffmpeg", Path("render.mp4"), Path("final.mp4"))
        self.assertLess(command.index("-n"), command.index("-i"))
        self.assertEqual(command[-1], "final.mp4")

if __name__ == "__main__":
    unittest.main()
