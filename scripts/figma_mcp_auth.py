#!/usr/bin/env python3
"""
Figma MCP OAuth (stdlib only, Mac + Windows).
Registers as "Claude Code (figma)" and saves tokens for Antigravity / OpenCode / LM Studio.
"""

from __future__ import annotations

import hashlib
import http.server
import json
import os
import secrets
import subprocess
import sys
import threading
import urllib.error
import urllib.parse
import urllib.request
from getpass import getpass
from pathlib import Path

REDIRECT_PORT = 3000
REDIRECT_URI = f"http://127.0.0.1:{REDIRECT_PORT}/callback"
WELL_KNOWN = "https://api.figma.com/.well-known/oauth-authorization-server"
CLIENT_NAME = "Claude Code (figma)"


def fail(msg: str) -> None:
    print(f"\nError: {msg}", file=sys.stderr)
    sys.exit(1)


def http_get(url: str) -> dict:
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode())


def http_post_json(url: str, payload: dict, headers: dict | None = None) -> dict:
    data = json.dumps(payload).encode()
    request = urllib.request.Request(url, data=data, method="POST")
    request.add_header("Content-Type", "application/json")
    for key, value in (headers or {}).items():
        request.add_header(key, value)
    try:
        with urllib.request.urlopen(request) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as error:
        body = error.read().decode()
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            fail(f"HTTP {error.code} from {url}: {body}")


def http_post_form(url: str, fields: dict) -> dict:
    data = urllib.parse.urlencode(fields).encode()
    request = urllib.request.Request(url, data=data, method="POST")
    request.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urllib.request.urlopen(request) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as error:
        body = error.read().decode()
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            fail(f"HTTP {error.code} from {url}: {body}")


def b64url(data: bytes) -> str:
    import base64

    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def pkce_pair() -> tuple[str, str]:
    verifier = b64url(secrets.token_bytes(48))[:64]
    challenge = b64url(hashlib.sha256(verifier.encode()).digest())
    return verifier, challenge


def open_browser(url: str) -> None:
    if sys.platform == "win32":
        os.startfile(url)  # type: ignore[attr-defined]
        return
    if sys.platform == "darwin":
        subprocess.Popen(["open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    subprocess.Popen(["xdg-open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def wait_for_callback(port: int) -> tuple[str, str]:
    result: dict[str, str] = {}
    server: http.server.HTTPServer | None = None

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *_args) -> None:
            return

        def do_GET(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            params = urllib.parse.parse_qs(parsed.query)
            result["code"] = params.get("code", [""])[0]
            result["state"] = params.get("state", [""])[0]
            body = (
                b"<html><body style='font-family:sans-serif;padding:2em'>"
                b"<h2>Authorized</h2><p>You can close this tab.</p></body></html>"
            )
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            if server is not None:
                threading.Thread(target=server.shutdown, daemon=True).start()

    server = http.server.HTTPServer(("127.0.0.1", port), Handler)
    server.serve_forever()
    return result.get("code", ""), result.get("state", "")


def authenticate() -> dict:
    print("=== Paso 1/2: Login en Figma ===\n")
    print("Necesitas TU token personal de Figma (solo se usa en este PC).\n")
    print("  1. Abre figma.com e inicia sesion")
    print("  2. Avatar (arriba izq.) → Settings → Security")
    print("  3. Personal access tokens → Generate new token")
    print("  4. Copia el token y pegalo aqui\n")

    pat = os.environ.get("FIGMA_PERSONAL_ACCESS_TOKEN", "").strip()
    if not pat:
        pat = getpass("Pega tu token de Figma (no se vera al escribir): ").strip()
    else:
        print("Token encontrado en variable de entorno.\n")
    if not pat:
        fail("No pegaste ningun token. Crea uno en Figma → Settings → Security.")

    print("\nDiscovering OAuth endpoints...")
    meta = http_get(WELL_KNOWN)
    auth_endpoint = meta.get("authorization_endpoint") or fail("Missing authorization_endpoint")
    token_endpoint = meta.get("token_endpoint") or fail("Missing token_endpoint")
    reg_endpoint = meta.get("registration_endpoint", "https://api.figma.com/v1/oauth/mcp/register")

    print(f"Registering OAuth client as '{CLIENT_NAME}'...")
    registration = http_post_json(
        reg_endpoint,
        {
            "client_name": CLIENT_NAME,
            "redirect_uris": [REDIRECT_URI],
            "grant_types": ["authorization_code", "refresh_token"],
            "response_types": ["code"],
            "token_endpoint_auth_method": "none",
        },
        headers={"X-Figma-Token": pat},
    )
    client_id = registration.get("client_id")
    if not client_id:
        fail(f"Registration failed: {json.dumps(registration, indent=2)}")

    client_secret = registration.get("client_secret", "")
    code_verifier, code_challenge = pkce_pair()
    state = secrets.token_hex(16)

    params = urllib.parse.urlencode(
        {
            "response_type": "code",
            "client_id": client_id,
            "redirect_uri": REDIRECT_URI,
            "scope": "mcp:connect",
            "state": state,
            "code_challenge": code_challenge,
            "code_challenge_method": "S256",
            "resource": "https://mcp.figma.com/mcp",
        }
    )
    auth_url = f"{auth_endpoint}?{params}"

    print("\nSe abrira el navegador.")
    print("Pulsa ALLOW / PERMITIR con TU cuenta de Figma.\n")
    print(f"Si no se abre solo, copia esta URL:\n{auth_url}\n")
    try:
        open_browser(auth_url)
    except OSError:
        print("(Abre la URL manualmente en tu navegador.)\n")

    print(f"Esperando autorizacion en {REDIRECT_URI} ...")
    try:
        code, got_state = wait_for_callback(REDIRECT_PORT)
    except KeyboardInterrupt:
        fail("Interrupted.")

    if not code:
        fail("No authorization code received.")
    if got_state != state:
        print("Warning: OAuth state mismatch.")

    token_fields = {
        "grant_type": "authorization_code",
        "client_id": client_id,
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "code_verifier": code_verifier,
    }
    if client_secret:
        token_fields["client_secret"] = client_secret

    print("Exchanging code for tokens...")
    tokens = http_post_form(token_endpoint, token_fields)
    access_token = tokens.get("access_token")
    if not access_token:
        fail(f"Token exchange failed: {json.dumps(tokens, indent=2)}")

    return {
        "client_id": client_id,
        "client_secret": client_secret,
        "access_token": access_token,
        "refresh_token": tokens.get("refresh_token", ""),
        "expires_in": tokens.get("expires_in", 0),
    }


def save_tokens(output_path: Path, data: dict) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    output_path.chmod(0o600)


def main() -> None:
    tokens = authenticate()
    output = Path(__file__).resolve().parent.parent / "figma-mcp-tokens.json"
    save_tokens(output, tokens)
    print(f"\nToken guardado en: {output}")
    print("(Es personal — no lo compartas ni lo subas a git.)\n")
    print("Siguiente: el script de configuracion continuara solo...")


if __name__ == "__main__":
    main()
