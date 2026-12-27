import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".claude" / "skills" / "master-production"
SKILL_FILE = SKILL_DIR / "SKILL.md"


class MasterSkillIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL_FILE.read_text(encoding="utf-8")
        cls.guide_text = (ROOT / "docs" / "claude-free-guide.md").read_text(encoding="utf-8")
        cls.integration_text = (ROOT / "docs" / "skill-integration.md").read_text(encoding="utf-8")

    def test_frontmatter_and_claude_free_host(self):
        self.assertTrue(self.skill_text.startswith("---\n"))
        frontmatter = self.skill_text.split("---\n", 2)[1]
        self.assertRegex(frontmatter, r"(?m)^name: master-production$")
        self.assertRegex(frontmatter, r"(?m)^description: .+")
        self.assertIn("Claude.ai free plan", self.skill_text)
        self.assertIn("not an automatically installed Skill", self.skill_text)
        self.assertNotIn("invoke with slash command", self.skill_text)

    def test_required_project_docs_and_workflow_modules_exist(self):
        for path in (
            "docs/architecture.md", "docs/production-rules.md", "docs/visual-identity.md",
            "docs/data-contract.md", "docs/validation-rules.md", "docs/safety.md",
        ):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertIn(path, self.skill_text)
        for name in ("01-research-and-story.md", "02-visual-planning.md",
                     "03-data-and-production-handoff.md", "04-quality-control-and-delivery.md"):
            with self.subTest(module=name):
                self.assertTrue((SKILL_DIR / "references" / name).is_file())
                self.assertIn(name, self.skill_text)

    def test_canonical_schema_and_validator_references(self):
        handoff = (SKILL_DIR / "references" / "03-data-and-production-handoff.md").read_text(encoding="utf-8")
        for path in ("schemas/project.schema.json", "schemas/example-project.json",
                     "docs/data-contract.md", "src/validation/validate_project.py"):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertIn(path, handoff)

    def test_free_guide_and_integration_describe_manual_handoff(self):
        for phrase in ("Claude.ai gratis", "Prompt awal siap salin", "secara manual"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.guide_text)
        self.assertIn("Uji penerimaan manual", self.integration_text)
        self.assertIn("docs/claude-free-acceptance-test.md", self.integration_text)

    def test_templates_and_manual_acceptance_test_exist(self):
        for path in ("templates/phase-report.md", "templates/claim-ledger.md",
                     "templates/storyboard.md", "docs/claude-free-acceptance-test.md"):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
        for path in ("templates/phase-report.md", "templates/claim-ledger.md", "templates/storyboard.md"):
            self.assertIn(path, self.skill_text)
        self.assertIn("docs/claude-free-acceptance-test.md", self.guide_text)

    def test_each_workflow_module_has_outputs_and_gates(self):
        checks = {
            "01-research-and-story.md": ("Claim ledger", "Phase gate"),
            "02-visual-planning.md": ("Required output", "Phase gate"),
            "03-data-and-production-handoff.md": ("Validation sequence", "Side-effect boundary"),
            "04-quality-control-and-delivery.md": ("Human review", "Release gate"),
        }
        for name, phrases in checks.items():
            content = (SKILL_DIR / "references" / name).read_text(encoding="utf-8")
            for phrase in phrases:
                with self.subTest(module=name, phrase=phrase):
                    self.assertIn(phrase, content)

    def test_evidence_vocabulary_and_safety_gates_are_explicit(self):
        for phrase in ("Direncanakan", "Disusun", "Diterapkan", "Divalidasi",
                       "Diuji", "Dijalankan", "Ditinjau manusia"):
            self.assertIn(phrase, self.skill_text)
        self.assertIn("explicit approval", self.skill_text)
        self.assertIn("never claim", self.skill_text.lower())

    def test_manual_test_covers_critical_failure_modes(self):
        content = (ROOT / "docs" / "claude-free-acceptance-test.md").read_text(encoding="utf-8")
        for phrase in ("T01", "T10", "klaim", "Needs revision"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)


if __name__ == "__main__":
    unittest.main()
