# Figma MCP Setup

Conecta el **MCP remoto oficial de Figma** (~18 herramientas) en tu editor favorito **sin Node.js**.  
Un script en Python, OAuth con tu cuenta Figma, y listo.

> Cada persona usa **su propia cuenta Figma**. Los tokens nunca se suben al repositorio.

---

## ¿Para qué sirve?

Figma ofrece un servidor MCP en `https://mcp.figma.com/mcp` con herramientas para leer diseños, metadatos, capturas, Code Connect, etc. Configurarlo a mano en cada IDE suele ser confuso (OAuth, formatos distintos de `mcp.json`, servidores locales que solo dan 2 tools).

Este proyecto automatiza:

1. **Registro OAuth** (como cliente “Claude Code (figma)”)
2. **Guardado seguro** del token en tu máquina
3. **Escritura de la config** en el IDE que elijas

---

## Editores compatibles

| IDE | Comando | Nombre del servidor | Dónde queda la config |
|-----|---------|---------------------|------------------------|
| **Google Antigravity** | `--target antigravity` | `figma-remote` | `~/.gemini/config/mcp_config.json` |
| **OpenCode** | `--target opencode` | `figma` | `~/.config/opencode/opencode.json` + `mcp-auth.json` |
| **LM Studio** (≥ 0.3.17) | `--target lmstudio` | `figma` | `~/.lmstudio/mcp.json` |

Solo **un IDE por ejecución**. Si quieres otro después, repite con otro `--target` y `--skip-auth`.

---

## Requisitos

- **Python 3.9+** ([python.org/downloads](https://www.python.org/downloads/))
- **Cuenta Figma** (gratis o de pago)
- **Token personal de Figma** (Settings → Security → Personal access tokens)
- **No necesitas Node.js**

---

## Instalación rápida

```bash
git clone https://github.com/Raul-Marin/figma-mcp-antigravity.git
cd figma-mcp-antigravity
python3 scripts/setup.py --target antigravity   # o opencode / lmstudio
```

**Windows:** sustituye `python3` por `python`.

### Qué pasará

1. Te pedirá pegar tu **token personal de Figma** (no se muestra al escribir).
2. Se abrirá el **navegador** → pulsa **Allow** con tu cuenta.
3. El script escribirá la config en tu IDE.
4. **Cierra y vuelve a abrir** el IDE.

### Segundo IDE (sin repetir OAuth)

```bash
python3 scripts/setup.py --target lmstudio --skip-auth
```

---

## Comprobar que funciona

| IDE | Cómo verificar |
|-----|----------------|
| **Antigravity** | Panel MCP → servidor `figma-remote` → ~18 tools (no `figma-dev-mode`, que solo da 2) |
| **OpenCode** | `opencode mcp list` → `figma` conectado |
| **LM Studio** | Server Settings → *Allow calling servers from mcp.json* → Program → `figma` en `mcp.json` |

---

## Usar como skill (Cursor / Antigravity)

Copia la carpeta a:

| Entorno | Ruta |
|---------|------|
| Antigravity (global) | `~/.gemini/antigravity/skills/figma-mcp-antigravity/` |
| Proyecto | `.agent/skills/figma-mcp-antigravity/` |

En el chat del agente:

> Configura Figma MCP en Antigravity

El agente sigue `SKILL.md` y te guía paso a paso.

**LM Studio** no ejecuta skills: usa el script desde terminal o pide al agente en Cursor/Antigravity que lance `setup.py --target lmstudio`.

---

## Estructura del repositorio

| Archivo | Descripción |
|---------|-------------|
| [GUIA-USUARIO.md](GUIA-USUARIO.md) | Guía detallada para quien no usa terminal a diario |
| [SKILL.md](SKILL.md) | Instrucciones para agentes de IA (Cursor, Antigravity) |
| [SHARE.md](SHARE.md) | Cómo compartir sin filtrar tokens |
| `scripts/setup.py` | Instalador principal |
| `scripts/figma_mcp_auth.py` | Solo OAuth |
| `scripts/setup_*.py` | Config por IDE |
| `scripts/check_share_safe.py` | Comprueba que no hay secretos antes de publicar |

---

## Seguridad y privacidad

- `figma-mcp-tokens.json` se crea **solo en tu PC** y está en `.gitignore`.
- **No compartas** ese archivo, ni tu `mcp_config.json`, ni `~/.lmstudio/mcp.json` con tokens.
- Si pegaste un token en un chat o issue, **revócalo** en Figma y genera uno nuevo.

Antes de hacer fork o PR con cambios locales:

```bash
python3 scripts/check_share_safe.py
```

---

## Solución de problemas

| Problema | Solución |
|----------|----------|
| `python3: command not found` | Instala Python y reinicia la terminal |
| Error 403 al registrar OAuth | Token Figma incorrecto o caducado — crea uno nuevo |
| Solo 2 tools en Antigravity | Usa `figma-remote`, no el plugin dev-mode |
| LM Studio no carga MCP | Versión ≥ 0.3.17 y activar *Allow calling servers from mcp.json* |
| Token caducado (meses después) | Vuelve a ejecutar `setup.py` sin `--skip-auth` |

Más detalle: [GUIA-USUARIO.md](GUIA-USUARIO.md) → sección *Si algo falla*.

---

## Contribuir

Issues y PRs bienvenidos. No incluyas tokens ni archivos personales en los commits.

---

## Licencia

MIT — ver [LICENSE](LICENSE).
