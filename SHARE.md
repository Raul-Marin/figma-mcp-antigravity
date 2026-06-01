# Cómo compartir esta skill (sin tus tokens)

Cada persona debe **autenticarse con su propia cuenta Figma**. Los tokens son personales y no se comparten.

## Qué SÍ enviar

La carpeta `figma-mcp-antigravity/` **sin** estos archivos:

- `figma-mcp-tokens.json` (se crea al ejecutar el setup)
- `.env` (si existe)

Formas de compartir:

- ZIP de la carpeta
- Repo git (`.gitignore` ya excluye tokens)
- Copiar a `.agent/skills/figma-mcp-antigravity/` en un repo de equipo

## Qué NO enviar nunca

| Archivo | Motivo |
|---------|--------|
| `figma-mcp-tokens.json` | Token OAuth personal |
| `~/.gemini/config/mcp_config.json` | Tiene Bearer token embebido |
| `~/.local/share/opencode/mcp-auth.json` | Tokens OpenCode |
| `~/.lmstudio/mcp.json` | Bearer token LM Studio |

## Qué hace cada persona (en su PC)

Sigue **[GUIA-USUARIO.md](GUIA-USUARIO.md)** — guía paso a paso para quien no sepa de terminal.

Resumen:

1. Comprobar Python (`python3 --version`)
2. Copiar la carpeta a `~/.gemini/antigravity/skills/` o `.agent/skills/`
3. Crear **su** token en Figma (Settings → Security)
4. Ejecutar:

```bash
python3 scripts/setup.py --target antigravity   # o opencode / lmstudio (uno por vez)
```

5. Autorizar en **su** navegador con **su** cuenta Figma
6. Reiniciar su IDE

Los tokens quedan **solo en su máquina**:

| IDE | Dónde se guardan |
|-----|------------------|
| Antigravity | `~/.gemini/config/mcp_config.json` |
| OpenCode | `~/.local/share/opencode/mcp-auth.json` |
| LM Studio | `~/.lmstudio/mcp.json` |

Nada de eso va dentro de la carpeta compartida.

## Comprobar antes de enviar un ZIP

```bash
# No debe devolver nada
find figma-mcp-antigravity -name 'figma-mcp-tokens.json'
grep -r 'figu_' figma-mcp-antigravity || echo "OK: sin tokens"
```
