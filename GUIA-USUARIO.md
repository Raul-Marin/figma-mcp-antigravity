# Guía paso a paso — Figma MCP en Antigravity, OpenCode o LM Studio

Esta guía está pensada para **cualquier persona**, aunque no sepa de terminal ni de tokens.  
**Cada uno usa su propia cuenta Figma** — nadie comparte contraseñas ni tokens.

---

## Antes de empezar — checklist

Marca lo que ya tengas:

- [ ] **Antigravity**, **OpenCode** y/o **LM Studio** instalado
- [ ] **Python 3** (abajo te explicamos cómo comprobarlo)
- [ ] **Cuenta Figma** (gratis o de pago)
- [ ] La carpeta **`figma-mcp-antigravity`** descargada o copiada en tu PC

**No necesitas:** Node.js, OpenCode (si solo usas Antigravity), ni la app Codex.

---

## Paso 1 — Comprobar Python

### Mac

1. Abre **Terminal** (Spotlight → escribe `Terminal` → Enter).
2. Escribe y pulsa Enter:

```bash
python3 --version
```

3. Si ves algo como `Python 3.11.x` → **listo**.
4. Si dice *command not found* → instala desde [python.org/downloads](https://www.python.org/downloads/) (botón amarillo "Download").

### Windows

1. Abre **PowerShell** o **Símbolo del sistema** (busca "PowerShell" en el menú Inicio).
2. Escribe:

```bash
python --version
```

3. Si no funciona, prueba `py --version`.
4. Si ninguno funciona → instala Python desde [python.org/downloads](https://www.python.org/downloads/) y **marca la casilla "Add Python to PATH"** durante la instalación.

---

## Paso 2 — Colocar la carpeta

Tienes dos opciones:

### Opción A — Usar la skill en Antigravity (recomendado)

Copia la carpeta `figma-mcp-antigravity` a:

**Mac:**
```
/Users/TU_USUARIO/.gemini/antigravity/skills/figma-mcp-antigravity/
```

**Windows:**
```
C:\Users\TU_USUARIO\.gemini\antigravity\skills\figma-mcp-antigravity\
```

> Tip Mac: en Terminal puedes arrastrar la carpeta después de escribir `open ` para ver la ruta.

### Opción B — Solo ejecutar el script (sin skill)

Deja la carpeta donde quieras (Escritorio, Documentos…) y recuerda la ruta.

---

## Paso 3 — Crear tu token en Figma (solo la primera vez)

1. Abre [figma.com](https://figma.com) e **inicia sesión con tu cuenta**.
2. Haz clic en tu **avatar** (arriba a la izquierda) → **Settings**.
3. Ve a **Security**.
4. Busca **Personal access tokens** → **Generate new token**.
5. Ponle un nombre (ej. `MCP Antigravity`) y créalo.
6. **Copia el token** — solo se muestra una vez. Guárdalo un momento en un bloc de notas.

> Este token es **tuyo**. No se lo pases a nadie. El script lo usa solo en tu PC para el login.

---

## Paso 4 — Ejecutar el instalador

1. Abre **Terminal** (Mac) o **PowerShell** (Windows).
2. Ve a la carpeta. Ejemplo si está en el Escritorio:

**Mac:**
```bash
cd ~/Desktop/figma-mcp-antigravity
```

**Windows:**
```bash
cd Desktop\figma-mcp-antigravity
```

3. Ejecuta **uno** de estos comandos según tu IDE:

| Quiero usar… | Comando (Mac) | Comando (Windows) |
|--------------|---------------|-------------------|
| **Antigravity** | `python3 scripts/setup.py --target antigravity` | `python scripts/setup.py --target antigravity` |
| **OpenCode** | `python3 scripts/setup.py --target opencode` | `python scripts/setup.py --target opencode` |
| **LM Studio** | `python3 scripts/setup.py --target lmstudio` | `python scripts/setup.py --target lmstudio` |

> Solo **un IDE por ejecución**. Si quieres otro después, repite el comando con otro `--target` (usa `--skip-auth` si ya tienes tokens).

4. Cuando te lo pida, **pega tu token de Figma** (no se verá mientras escribes — es normal).
5. Se abrirá el **navegador** → pulsa **Allow / Permitir** con **tu cuenta Figma**.
6. Vuelve a la terminal — debería decir que todo fue bien.

---

## Paso 5 — Reiniciar tu IDE

1. **Cierra por completo** Antigravity, OpenCode o LM Studio (no solo la ventana del proyecto).
2. Vuelve a abrirlo.

---

## Paso 6 — Comprobar que funciona

### Antigravity

1. Abre el panel del agente.
2. Menú **"..."** → **Manage MCP Servers**.
3. Busca el servidor **`figma-remote`**.
4. Debe mostrar **unas 18 herramientas** (no solo 2).

Si ves solo 2 tools, probablemente estás mirando **Dev Mode** (plugin local). El correcto es **`figma-remote`**.

### OpenCode

En terminal:

```bash
opencode mcp list
```

Debe aparecer **`figma`** como conectado.

### LM Studio

Requisitos: **LM Studio v0.3.17 o superior**.

1. Abre **Server Settings** (ajustes del servidor local).
2. Activa **Allow calling servers from mcp.json** (solo la primera vez).
3. Pestaña **Program** → **Install** → **Edit mcp.json** — debe aparecer el servidor **`figma`**.
4. En el chat, activa el MCP **figma** y comprueba que carga **~18 herramientas**.

> Los modelos locales tienen contexto limitado; si va lento, limita las tools que expone Figma.

---

## Usar la skill desde Antigravity (sin terminal)

Si copiaste la carpeta al paso 2 (Opción A):

1. Abre Antigravity.
2. En el chat del agente escribe, por ejemplo:

> **Configura Figma MCP en Antigravity**

3. El agente te irá guiando. Cuando te pida el token o abrir el navegador, hazlo tú.
4. Reinicia Antigravity al terminar.

---

## Si algo falla

| Problema | Qué hacer |
|----------|-----------|
| `python3: command not found` | Instala Python (Paso 1) |
| Error 403 al registrar | Revisa que el token Figma sea correcto y recién creado |
| Solo 2 tools (Antigravity) | Usa `figma-remote`, no dev-mode |
| LM Studio no carga MCP | Versión ≥ 0.3.17 y activar "Allow calling servers from mcp.json" |
| El navegador no se abre | Copia la URL que sale en terminal y ábrela manualmente |
| Token caducado (meses después) | Repite el **Paso 4** |

---

## Renovar más adelante

Cuando Figma deje de responder o pase mucho tiempo:

```bash
cd ruta/a/figma-mcp-antigravity
python3 scripts/setup.py --target antigravity
```

(Misma ruta y mismo comando que la primera vez.)

---

## Privacidad — qué NO compartir

| Archivo | ¿Compartir? |
|---------|-------------|
| La carpeta `figma-mcp-antigravity` (sin tokens) | ✅ Sí |
| `figma-mcp-tokens.json` | ❌ Nunca — es personal |
| Tu `mcp_config.json` de Antigravity | ❌ Nunca |

Cada compañero repite esta guía con **su** cuenta Figma.

---

## Referencia rápida (para quien ya sabe)

```bash
python3 scripts/setup.py --target antigravity   # Antigravity
python3 scripts/setup.py --target opencode      # OpenCode
python3 scripts/setup.py --target lmstudio      # LM Studio
python3 scripts/setup.py --target opencode --skip-auth   # 2.º IDE sin repetir OAuth
python3 scripts/check_share_safe.py             # Antes de compartir la carpeta
```

Más info para quien reparte la skill: [SHARE.md](SHARE.md)
