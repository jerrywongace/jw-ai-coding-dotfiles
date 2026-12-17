"""Scaffold a clean Python project with unittest + GitHub Actions CI + zero-leak .gitignore."""

from __future__ import annotations

from pathlib import Path


CI_YML = """name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: python -m unittest discover -s tests -v
"""


def scaffold_project(target_dir: str | Path, project_name: str) -> Path:
    root = Path(target_dir)
    (root / "src").mkdir(parents=True, exist_ok=True)
    (root / "tests").mkdir(parents=True, exist_ok=True)
    (root / ".github" / "workflows").mkdir(parents=True, exist_ok=True)

    (root / "README.md").write_text(f"# {project_name}\n\nScaffolded with jw-ai-coding-dotfiles.\n", encoding="utf-8")
    (root / ".gitignore").write_text("__pycache__/\n*.py[cod]\n.env\n.venv/\n", encoding="utf-8")
    (root / ".github" / "workflows" / "ci.yml").write_text(CI_YML, encoding="utf-8")
    (root / "src" / "__init__.py").write_text("", encoding="utf-8")
    (root / "tests" / "test_smoke.py").write_text(
        "import unittest\n\nclass SmokeTest(unittest.TestCase):\n    def test_ok(self):\n        self.assertTrue(True)\n",
        encoding="utf-8",
    )
    return root
