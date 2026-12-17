# AGENTS.md — AI Coding Engineering Standards

## 1. Core Workflow
1. Read relevant modules before editing; avoid speculative rewrites.
2. Keep functions single-purpose with explicit type annotations.
3. Every behavioral change ships with unit tests under `tests/`.
4. Run `python scripts/secret_scan.py --root .` before committing.

## 2. Security & Zero-Leak Guardrails
- Never commit API keys, bearer tokens, `.env` files, or private phone/ID strings.
- Load all external endpoints and secrets from environment variables.
- Never fabricate metrics, test results, or external citations.
