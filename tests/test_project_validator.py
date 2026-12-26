import copy
import json
import unittest
from pathlib import Path

from src.validation.validate_project import DEFAULT_SCHEMA, _is_safe_relative_path, validate_project_data


ROOT = Path(__file__).resolve().parents[1]


class ProjectValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(DEFAULT_SCHEMA.read_text(encoding="utf-8"))
        cls.example = json.loads((ROOT / "schemas" / "example-project.json").read_text(encoding="utf-8"))

    def test_example_project_is_valid(self):
        self.assertEqual([], validate_project_data(copy.deepcopy(self.example), self.schema))

    def test_missing_required_project_field_fails_schema(self):
        project = copy.deepcopy(self.example)
        del project["project"]["title"]
        errors = validate_project_data(project, self.schema)
        self.assertTrue(any("title" in error for error in errors))

    def test_unknown_claim_reference_fails(self):
        project = copy.deepcopy(self.example)
        project["script"]["segments"][0]["claim_ids"] = ["claim-does-not-exist"]
        errors = validate_project_data(project, self.schema)
        self.assertTrue(any("claim ID yang tidak ada" in error for error in errors))

    def test_verified_claim_requires_source(self):
        project = copy.deepcopy(self.example)
        project["research"]["claims"] = [{
            "id": "claim-one",
            "statement": "Contoh klaim",
            "status": "verified",
            "source_ids": []
        }]
        errors = validate_project_data(project, self.schema)
        self.assertTrue(any("berstatus verified" in error for error in errors))

    def test_timing_cannot_exceed_project_duration(self):
        project = copy.deepcopy(self.example)
        project["script"]["segments"][0]["end_ms"] = 61000
        errors = validate_project_data(project, self.schema)
        self.assertTrue(any("melewati target_duration_ms" in error for error in errors))

    def test_path_traversal_is_rejected(self):
        self.assertFalse(_is_safe_relative_path("../../outside.blend"))

    def test_windows_drive_path_is_rejected(self):
        self.assertFalse(_is_safe_relative_path("C:/private/secret.wav"))

    def test_absolute_path_is_rejected(self):
        self.assertFalse(_is_safe_relative_path("/etc/passwd"))

    def test_safe_relative_path_is_accepted(self):
        self.assertTrue(_is_safe_relative_path("assets/audio/voice.wav"))

    def test_duplicate_ids_in_collection_are_rejected(self):
        project = copy.deepcopy(self.example)
        project["script"]["segments"].append(copy.deepcopy(project["script"]["segments"][0]))
        errors = validate_project_data(project, self.schema)
        self.assertTrue(any("ID harus unik" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
