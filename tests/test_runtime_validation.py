from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from src.validation.runtime import (
    resolve_output_path, resolve_project_asset, validate_project_or_raise,
)

ROOT = Path(__file__).resolve().parents[1]


class RuntimeValidationGuardTests(unittest.TestCase):
    def test_repository_example_passes_mandatory_validation(self):
        result = validate_project_or_raise(ROOT / "schemas" / "example-project.json")
        self.assertEqual(result, (ROOT / "schemas" / "example-project.json").resolve())

    def test_invalid_project_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / "project.json"
            project.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Project validation failed"):
                validate_project_or_raise(project)

    def test_project_asset_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / "project.json"
            project.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unsafe project asset path"):
                resolve_project_asset(project, "../outside.wav")

    def test_project_asset_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            project = root / "project.json"
            project.write_text("{}", encoding="utf-8")
            external = Path(outside) / "voice.wav"
            external.write_bytes(b"placeholder")
            link = root / "linked.wav"
            try:
                link.symlink_to(external)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation is unavailable on this platform")
            with self.assertRaisesRegex(ValueError, "escapes project directory"):
                resolve_project_asset(project, "linked.wav")

    def test_output_path_rejects_workspace_escape(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            with self.assertRaisesRegex(ValueError, "inside workspace"):
                resolve_output_path(Path(outside) / "final.mp4", Path(directory))

    def test_output_path_accepts_new_file_inside_workspace(self):
        with tempfile.TemporaryDirectory() as directory:
            result = resolve_output_path(Path("output/final.mp4"), Path(directory))
            self.assertEqual(result, (Path(directory) / "output/final.mp4").resolve())


if __name__ == "__main__":
    unittest.main()
