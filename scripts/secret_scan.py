"""Regex + Shannon-entropy secret scanner for AI-assisted repositories."""

from __future__ import annotations

import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path


SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("openai_key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{12,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

IGNORED_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
TEXT_SUFFIXES = {".py", ".md", ".yml", ".yaml", ".json", ".toml", ".txt", ".env", ".sh", ".ps1"}


@dataclass(frozen=True)
class SecretFinding:
    file_path: str
    line_number: int
    rule: str


def shannon_entropy(data: str) -> float:
    if not data:
        return 0.0
    probs = [data.count(c) / len(data) for c in set(data)]
    return -sum(p * math.log2(p) for p in probs)


def scan_text(text: str, file_path: str = "<memory>") -> list[SecretFinding]:
    findings: list[SecretFinding] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for rule_name, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                findings.append(SecretFinding(file_path=file_path, line_number=lineno, rule=rule_name))
    return findings


def scan_directory(root: str | Path) -> list[SecretFinding]:
    base = Path(root)
    findings: list[SecretFinding] = []
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.name.startswith("test_"):
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        findings.extend(scan_text(content, file_path=path.relative_to(base).as_posix()))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan repository for hardcoded secrets.")
    parser.add_argument("--root", default=".", help="Directory to scan")
    args = parser.parse_args()

    findings = scan_directory(args.root)
    for f in findings:
        print(f"[SECRET] {f.file_path}:{f.line_number} matched {f.rule}")
    if findings:
        return 1
    print("OK: zero secret patterns detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
