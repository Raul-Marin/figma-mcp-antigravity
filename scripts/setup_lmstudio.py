#!/usr/bin/env python3
"""Write Figma MCP config for LM Studio (~/.lmstudio/mcp.json)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tokens_util import SERVER_URL, load_tokens, verify_mcp

SERVER_KEY = "figma"
CONFIG_PATH = Path.home() / ".lmstudio" / "mcp.json"


def merge_config(config_path: Path, access_token: str) -> None:
    config_path.parent.mkdir(parents=True, exist_ok=True)
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
    else:
        config = {"mcpServers": {}}

    servers = config.setdefault("mcpServers", {})
    servers[SERVER_KEY] = {
        "url": SERVER_URL,
        "headers": {
            "Authorization": f"Bearer {access_token}",
        },
    }

    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    data = load_tokens()
    access_token = data["access_token"]
    merge_config(CONFIG_PATH, access_token)

    try:
        tool_count = verify_mcp(access_token)
    except Exception as error:
        tool_count = 0
        print(f"Warning: could not verify MCP ({error})")

    print(f"Updated: {CONFIG_PATH}")
    print(f"Added server: {SERVER_KEY} (remote, Cursor-style mcp.json)")
    if tool_count:
        print(f"Verified: MCP responds (~{tool_count}+ tools)")
    print("\nLM Studio (v0.3.17+):")
    print("  1. Server Settings → enable 'Allow calling servers from mcp.json'")
    print("  2. Program tab → Install → Edit mcp.json (or restart LM Studio)")
    print("  3. Check that 'figma' loads with ~18 tools in chat")


if __name__ == "__main__":
    main()
