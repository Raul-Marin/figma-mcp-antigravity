#!/usr/bin/env python3
"""Shared token loading for IDE setup scripts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

TOKEN_FILE = Path(__file__).resolve().parent.parent / "figma-mcp-tokens.json"
SERVER_URL = "https://mcp.figma.com/mcp"


def load_tokens() -> dict:
    if not TOKEN_FILE.exists():
        print(f"Missing {TOKEN_FILE.name} — run: python3 scripts/figma_mcp_auth.py")
        sys.exit(1)
    data = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
    if not data.get("access_token", "").strip():
        print(f"No access_token in {TOKEN_FILE.name}")
        sys.exit(1)
    return data


def verify_mcp(access_token: str) -> int:
    import re
    import urllib.request

    payload = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}
    ).encode()
    request = urllib.request.Request(
        SERVER_URL,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
    )
    with urllib.request.urlopen(request) as response:
        body = response.read().decode()
    return len(re.findall(r'"name":"([^"]+)"', body))
