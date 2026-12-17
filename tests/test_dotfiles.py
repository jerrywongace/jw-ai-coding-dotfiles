import tempfile
import unittest
from pathlib import Path

from scripts.init_project import scaffold_project
from scripts.secret_scan import scan_text, shannon_entropy


class TestAiCodingDotfiles(unittest.TestCase):
    def test_secret_scanner_detects_tokens_and_ignores_clean_text(self) -> None:
        clean = "FEISHU_WEBHOOK_URL=${FEISHU_WEBHOOK_URL}"
        self.assertEqual(scan_text(clean), [])

        leaked = "OPENAI_KEY=sk-1234567890abcdefghij123456"
        findings = scan_text(leaked)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "openai_key")
        self.assertGreater(shannon_entropy("aB9$xQ2!mZ7@pL4#"), 3.5)

    def test_scaffold_project_creates_ci_and_tests(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = scaffold_project(Path(tmpdir) / "demo-svc", "demo-svc")
            self.assertTrue((root / ".github" / "workflows" / "ci.yml").exists())
            self.assertTrue((root / "tests" / "test_smoke.py").exists())


if __name__ == "__main__":
    unittest.main()
