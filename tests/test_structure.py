import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/life-harness"


class StructureTest(unittest.TestCase):
    def test_skill_frontmatter_and_required_files(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertRegex(text, r"(?m)^name: life-harness$")
        self.assertRegex(text, r"(?m)^description: .+")
        self.assertLess(len(text.splitlines()), 500)
        self.assertTrue((SKILL / "scripts/lh-hermes-check.py").exists())
        for rel in ["references/interview.md", "references/model.md", "references/feedback.md", "references/safety.md", "references/adapter-hermes.md", "references/adapter-muse.md"]:
            self.assertTrue((SKILL / rel).exists(), rel)

    def test_domain_packs_have_required_sections_and_six_examples(self):
        for name in ["health", "finance", "legal", "career"]:
            text = (SKILL / "references/domains" / f"{name}.md").read_text(encoding="utf-8")
            for section in ["拆解框架", "情境範例", "量什麼", "不做與轉介"]:
                self.assertIn(section, text, f"{name} missing {section}")
            examples = re.findall(r"^\d+\. ", text, flags=re.M)
            self.assertGreaterEqual(len(examples), 6, name)

    def test_muse_adapter_contains_probe_and_fallback(self):
        text = (SKILL / "references/adapter-muse.md").read_text(encoding="utf-8")
        self.assertIn("P0 探測指令", text)
        self.assertIn("純對話降級版", text)
        self.assertIn("user_goal", text)


if __name__ == "__main__":
    unittest.main()
