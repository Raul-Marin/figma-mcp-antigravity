#!/usr/bin/env python3
"""Write figma-remote into Antigravity mcp_config.json (no Node required)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tokens_util import load_tokens, verify_mcp

SERVER_KEY = "figma-remote"
SERVER_URL = "https://mcp.figma.com/mcp"

CONFIG_CANDIDATES = [
    Path.home() / ".gemini" / "config" / "mcp_config.json",
    Path.home() / ".gemini" / "antigravity" / "mcp_config.json",
    Path.home() / ".gemini" / "antigravity-ide" / "mcp_config.json",
]


def find_config() -> Path:
    for candidate in CONFIG_CANDIDATES:
        if candidate.exists() and not candidate.is_symlink():
            return candidate
    for candidate in CONFIG_CANDIDATES:
        if candidate.exists():
            return candidate.resolve()
    default = CONFIG_CANDIDATES[0]
    default.parent.mkdir(parents=True, exist_ok=True)
    if not default.exists():
        default.write_text('{"mcpServers": {}}\n', encoding="utf-8")
    return default


def merge_config(config_path: Path, access_token: str) -> None:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    servers = config.setdefault("mcpServers", {})

    servers[SERVER_KEY] = {
        "serverUrl": SERVER_URL,
        "headers": {
            "Authorization": f"Bearer {access_token}",
        },
    }

    dev_mode = servers.get("figma-dev-mode-mcp-server")
    if isinstance(dev_mode, dict):
        dev_mode["disabled"] = True

    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    data = load_tokens()
    access_token = data["access_token"]
    config_path = find_config()
    merge_config(config_path, access_token)

    try:
        tool_count = verify_mcp(access_token)
    except Exception as error:
        tool_count = 0
        print(f"Warning: could not verify MCP ({error})")

    print(f"Updated: {config_path}")
    print(f"Added server: {SERVER_KEY} (direct remote, no Node)")
    if tool_count:
        print(f"Verified: MCP responds (~{tool_count}+ tools)")
    print("\nRestart Antigravity, then check MCP panel for 'figma-remote' (~18 tools).")


if __name__ == "__main__":
    main()
