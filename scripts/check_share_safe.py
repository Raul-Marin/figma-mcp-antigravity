#!/usr/bin/env python3
"""Verify the skill folder is safe to share (no personal tokens)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN_PATTERN = re.compile(r"figu_[A-Za-z0-9_-]+|figd_[A-Za-z0-9_-]+|figur_[A-Za-z0-9_-]+")
FORBIDDEN_FILES = ["figma-mcp-tokens.json", ".env"]


def main() -> None:
    issues: list[str] = []

    for name in FORBIDDEN_FILES:
        path = ROOT / name
        if path.exists():
            issues.append(f"Remove before sharing: {path.name}")

    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.name.endswith(".example.json") or path.name == ".gitignore":
            continue
        if "node_modules" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if TOKEN_PATTERN.search(text):
            issues.append(f"Possible token in: {path.relative_to(ROOT)}")

    if issues:
        print("NOT safe to share:\n")
        for item in issues:
            print(f"  - {item}")
        sys.exit(1)

    print("OK: safe to share (no personal tokens found).")
    print("Each user must run: python3 scripts/setup.py --target <IDE>")


if __name__ == "__main__":
    main()
