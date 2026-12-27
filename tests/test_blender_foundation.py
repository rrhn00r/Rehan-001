from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

from src.production.blender_utils import beat_frame_ranges, caption_word, frame_at_ms, object_name

ROOT = Path(__file__).resolve().parents[1]


class BlenderFoundationTests(unittest.TestCase):
    def test_all_blender_modules_are_valid_python_without_blender(self):
        for path in (ROOT / "src/production").glob("blender_*.py"):
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

    def test_millisecond_conversion_is_one_based(self):
        self.assertEqual(frame_at_ms(0, 24), 1)
        self.assertEqual(frame_at_ms(1000, 24), 25)

    def test_all_beats_receive_ordered_non_empty_frame_ranges(self):
        scene = {
            "id": "three-beats",
            "start_ms": 0,
            "end_ms": 3000,
            "beats": [
                {"id": "one"}, {"id": "two"}, {"id": "three"}
            ],
        }
        ranges = beat_frame_ranges(scene, 24)
        self.assertEqual(len(ranges), 3)
        self.assertEqual([item[0]["id"] for item in ranges], ["one", "two", "three"])
        self.assertTrue(all(start <= end for _, start, end in ranges))
        self.assertLess(ranges[0][2], ranges[1][1])

    def test_too_many_beats_for_scene_duration_fails(self):
        with self.assertRaises(ValueError):
            beat_frame_ranges(
                {"id": "short", "start_ms": 0, "end_ms": 50,
                 "beats": [{"id": "a"}, {"id": "b"}]},
                24,
            )

    def test_caption_is_short_and_deterministic(self):
        self.assertEqual(caption_word("Misteri di balik malam"), "MISTERI")
        self.assertEqual(caption_word(""), "REHN")
        self.assertLessEqual(len(caption_word("x" * 50)), 18)

    def test_object_names_are_sanitized(self):
        self.assertEqual(object_name("scene one", "beat/2"), "scene-one-beat-2")


if __name__ == "__main__":
    unittest.main()
