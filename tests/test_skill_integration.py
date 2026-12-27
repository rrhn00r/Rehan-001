import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".claude" / "skills" / "master-production"
SKILL_FILE = SKILL_DIR / "SKILL.md"


class MasterSkillIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL_FILE.read_text(encoding="utf-8")

    def test_skill_file_exists_with_required_frontmatter(self):
        self.assertTrue(self.skill_text.startswith("---\n"))
        frontmatter = self.skill_text.split("---\n", 2)[1]
        self.assertRegex(frontmatter, r"(?m)^name: master-production$")
        self.assertRegex(frontmatter, r"(?m)^description: .+")

    def test_skill_references_all_required_project_documents(self):
        required = [
            "docs/architecture.md",
            "docs/production-rules.md",
            "docs/visual-identity.md",
            "docs/data-contract.md",
            "docs/validation-rules.md",
            "docs/safety.md",
        ]
        for relative_path in required:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file(), relative_path)
                self.assertIn(relative_path, self.skill_text)

    def test_skill_references_all_workflow_modules(self):
        modules = [
            "01-research-and-story.md",
            "02-visual-planning.md",
            "03-data-and-production-handoff.md",
            "04-quality-control-and-delivery.md",
        ]
        for module in modules:
            with self.subTest(module=module):
                self.assertTrue((SKILL_DIR / "references" / module).is_file())
                self.assertIn(module, self.skill_text)

    def test_skill_uses_canonical_schema_and_validator_paths(self):
        handoff = (SKILL_DIR / "references" / "03-data-and-production-handoff.md").read_text(encoding="utf-8")
        for path in (
            "schemas/project.schema.json",
            "schemas/example-project.json",
            "docs/data-contract.md",
            "src/validation/validate_project.py",
        ):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertIn(path, handoff)

    def test_skill_contains_explicit_execution_and_approval_boundaries(self):
        for phrase in (
            "does not itself install tools",
            "Never imply an unavailable capability exists",
            "explicit approval",
            "Do not overwrite user work",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill_text)


if __name__ == "__main__":
    unittest.main()
