#!/usr/bin/env python3
"""Write Figma MCP config for OpenCode (mcp-auth.json + opencode.json)."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tokens_util import SERVER_URL, load_tokens, verify_mcp

MCP_NAME = "figma"
CONFIG_PATH = Path.home() / ".config" / "opencode" / "opencode.json"
AUTH_PATH = Path.home() / ".local" / "share" / "opencode" / "mcp-auth.json"


def build_auth_entry(data: dict) -> dict:
    expires_in = data.get("expires_in") or 0
    expires_at = time.time() + expires_in if expires_in else None

    entry: dict = {
        "serverUrl": SERVER_URL,
        "clientInfo": {
            "clientId": data["client_id"],
        },
        "tokens": {
            "accessToken": data["access_token"],
        },
    }

    if data.get("client_secret"):
        entry["clientInfo"]["clientSecret"] = data["client_secret"]
    if data.get("refresh_token"):
        entry["tokens"]["refreshToken"] = data["refresh_token"]
    if expires_at is not None:
        entry["tokens"]["expiresAt"] = expires_at

    return entry


def merge_auth(auth_path: Path, entry: dict) -> None:
    auth_path.parent.mkdir(parents=True, exist_ok=True)
    if auth_path.exists():
        auth = json.loads(auth_path.read_text(encoding="utf-8"))
    else:
        auth = {}
    auth[MCP_NAME] = entry
    auth_path.write_text(json.dumps(auth, indent=2) + "\n", encoding="utf-8")
    auth_path.chmod(0o600)


def merge_opencode_config(config_path: Path) -> None:
    config_path.parent.mkdir(parents=True, exist_ok=True)
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
    else:
        config = {"$schema": "https://opencode.ai/config.json"}

    mcp = config.setdefault("mcp", {})
    mcp[MCP_NAME] = {
        "type": "remote",
        "url": SERVER_URL,
        "enabled": True,
    }
    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    data = load_tokens()
    merge_auth(AUTH_PATH, build_auth_entry(data))
    merge_opencode_config(CONFIG_PATH)

    try:
        tool_count = verify_mcp(data["access_token"])
    except Exception as error:
        tool_count = 0
        print(f"Warning: could not verify MCP ({error})")

    print(f"Updated auth: {AUTH_PATH}")
    print(f"Updated config: {CONFIG_PATH}")
    print(f"Added MCP server: {MCP_NAME} (remote)")
    if tool_count:
        print(f"Verified: MCP responds (~{tool_count}+ tools)")
    print("\nRestart OpenCode or run: opencode mcp list")
    print("Check that 'figma' shows as connected.")


if __name__ == "__main__":
    main()
