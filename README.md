# jw-ai-coding-dotfiles

Opinionated AI-native engineering rules, zero-leak security checklists, secret scanner CLI, and clean project scaffolds for Claude Code, Cursor, and Codex workflows.

[![CI](https://github.com/jerrywongace/jw-ai-coding-dotfiles/actions/workflows/ci.yml/badge.svg)](https://github.com/jerrywongace/jw-ai-coding-dotfiles/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Components

- `rules/AGENTS.template.md`: Drop-in engineering guardrails for AI coding agents.
- `rules/zero-leak-checklist.md`: Pre-commit privacy and credential hygiene checklist.
- `scripts/secret_scan.py`: Zero-dependency secret pattern scanner wired into CI.
- `scripts/init_project.py`: Deterministic Python + `unittest` + GitHub Actions scaffolder.

## Quick Start

```bash
python -m unittest discover -s tests -v
python scripts/secret_scan.py --root .
```

## License

MIT © 2026 Jerry Wong
