#!/usr/bin/env python3
"""Figma MCP setup: OAuth + one IDE at a time (Antigravity, OpenCode, or LM Studio)."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOKEN_FILE = ROOT.parent / "figma-mcp-tokens.json"

TARGET_SCRIPTS = {
    "antigravity": "setup_antigravity.py",
    "opencode": "setup_opencode.py",
    "lmstudio": "setup_lmstudio.py",
}

TARGET_LABELS = {
    "antigravity": "Antigravity",
    "opencode": "OpenCode",
    "lmstudio": "LM Studio",
}

VERIFY_HINTS = {
    "antigravity": "Antigravity: MCP → 'figma-remote' (~18 tools)",
    "opencode": "OpenCode: opencode mcp list → 'figma' conectado",
    "lmstudio": "LM Studio: Program → mcp.json → 'figma' (~18 tools)",
}


def run(script: str) -> None:
    result = subprocess.run([sys.executable, str(ROOT / script)], check=False)
    if result.returncode != 0:
        sys.exit(result.returncode)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Configure Figma remote MCP for one IDE: Antigravity, OpenCode, or LM Studio"
    )
    parser.add_argument(
        "--target",
        choices=["antigravity", "opencode", "lmstudio"],
        required=True,
        help="IDE to configure (one at a time)",
    )
    parser.add_argument(
        "--skip-auth",
        action="store_true",
        help="Skip OAuth if figma-mcp-tokens.json already exists",
    )
    args = parser.parse_args()

    label = TARGET_LABELS[args.target]
    print(f"\n=== Figma MCP — configuracion ({label}) ===\n")
    print("Cada persona usa SU cuenta Figma. Los tokens quedan solo en tu PC.\n")
    print("Guia completa: GUIA-USUARIO.md en esta carpeta\n")

    if args.skip_auth and TOKEN_FILE.exists():
        print(f"Using existing tokens: {TOKEN_FILE}\n")
    else:
        run("figma_mcp_auth.py")
        print()

    print(f"--- {label} ---")
    run(TARGET_SCRIPTS[args.target])

    print("\n=== LISTO ===\n")
    print("Siguiente paso IMPORTANTE:")
    print(f"  1. Cierra {label} por completo")
    print("  2. Vuelve a abrirlo")
    print(f"  3. {VERIFY_HINTS[args.target]}")
    print("\nSi algo falla, lee GUIA-USUARIO.md seccion 'Si algo falla'.\n")


if __name__ == "__main__":
    main()
