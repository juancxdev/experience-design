# Instalación por proyecto

Esta carpeta es una skill autocontenida para OpenCode. El instalador incluido copia solo las instrucciones, referencias y scripts necesarios. No instala Penpot ni modifica la configuración personal del agente.

## Opción recomendada: GitHub + una instrucción a OpenCode

Publica como repositorio propio **solo los archivos del ZIP de esta skill**; deja `SKILL.md` y `scripts/install.py` en la raíz del repositorio. OpenCode descubre skills en `.opencode/skills/<id>/SKILL.md` del proyecto, no las instala automáticamente por leer un enlace de GitHub. El agente sí puede clonar el repositorio y ejecutar el instalador cuando la persona se lo indique. [Documentación oficial de skills de OpenCode](https://opencode.ai/docs/skills/).

La persona abre su proyecto en OpenCode y escribe:

> Instala la skill `experience-design` para **este proyecto** desde `https://github.com/juancxdev/experience-design`. Revisa su `README.md` y `scripts/install.py`, clona el repositorio temporalmente y ejecuta el instalador con `--project` apuntando a este proyecto. No cambies mi configuración global. Verifica que OpenCode detecte `experience-design` y dime si todavía falta conectar Penpot. No empieces a diseñar hasta que te dé la idea.

Esta instrucción instala la skill; **no presupone** una URL MCP común para todos. Cuando la persona tenga Penpot Cloud u otro servidor, configura `penpot` con la URL real y su autenticación mediante OpenCode. Penpot requiere conectar la pestaña del archivo incluso con MCP remoto. [Guía oficial de Penpot MCP](https://help.penpot.app/mcp/).

## Instalación manual en OpenCode

Desde un clon de NextHarness:

```sh
python3 packs/experience-design/scripts/install.py --project /ruta/a/mi-proyecto
cd /ruta/a/mi-proyecto
```

El instalador crea `.opencode/skills/experience-design/`. Sin `--mcp-url`, **no toca `opencode.json`**. Con `--mcp-url URL`, añade `mcp.servers.penpot` al `opencode.json` del proyecto. Si ya existe otro servidor `penpot` o el proyecto usa `opencode.jsonc`, se detiene antes de cambiar nada. Repetir el comando es idempotente; `--update` actualiza los archivos de una versión anterior y `--dry-run` muestra el plan. La URL debe ser la real del servidor elegido.

Para publicar la skill en un repositorio propio, distribuye `README.md`, `SKILL.md`, `OPERATING-MODEL.md`, `INSTALACION.md`, `references/` y `scripts/`. Los `experiments/`, capturas, builds Flutter y archivos personales son material de desarrollo, no parte de la instalación. Quien la instale desde ese repositorio ejecuta `python3 scripts/install.py --project /ruta/a/mi-proyecto` desde la carpeta de la skill.

También puedes generar un ZIP pequeño con `python3 packs/experience-design/scripts/package.py --output artifacts/experience-design/experience-design.zip` y publicarlo como archivo de una release. Tras extraerlo, el instalador queda en `experience-design/scripts/install.py`.

En OpenCode, inicia con `@experience-design` o pide explícitamente cargar `experience-design`. Cuando configures Penpot, verifica que `opencode mcp list` muestre `penpot` conectado. El estado MCP conectado solo valida el servidor: abre un archivo en Penpot y conecta la pestaña MCP. El agente debe comprobar `penpot.currentFile.id` mediante `execute_code` antes de escribir.

Los scripts de verificación leen `mcp.servers.penpot.url` del `opencode.json` del proyecto o la variable `PENPOT_MCP_URL`. Su cliente HTTP simple sirve para endpoints locales sin OAuth. En un MCP remoto con OAuth, el agente debe hacer la comprobación equivalente mediante su herramienta MCP autenticada; no pongas claves en la URL del script.

## Elegir Penpot

- **Penpot Cloud / MCP remoto:** configuración más simple cuando está disponible en la cuenta. Sigue el flujo oficial de integración y conexión. No guardes claves en `opencode.json`; usa OAuth.
- **Penpot propio en VPS:** despliega la pila oficial de Penpot con Docker Compose, dominio y TLS; después configura el MCP correspondiente. Esta skill solo necesita la URL MCP y la sesión del archivo, no controlar dónde vive Penpot.
- **Penpot local de desarrollo:** puede requerir servidor MCP y un puente WebSocket específico del entorno. `scripts/penpot-mcp-forward.sh` es solo para el laboratorio de NextHarness; no es una dependencia de instalación general.

Separar el frontend de Penpot en Netlify y el backend en un VPS requeriría adaptar el proxy del frontend, las rutas de API, el WebSocket y el exporter; la configuración oficial ya integra esos servicios. Para una instalación fácil, empieza con Cloud o con toda la pila en el VPS. Esa es una recomendación de despliegue, no una limitación demostrada de Netlify.

### Penpot Cloud con OpenCode

Penpot publica su MCP y su plan Cloud Professional como gratuitos. El costo del modelo de IA elegido en OpenCode es independiente. En [Penpot Cloud](https://design.penpot.app), abre **Your account → Integrations → MCP Server** para comprobar que esté disponible; actívalo si aparece desactivado. También puede activarse durante el inicio de sesión OAuth del cliente.

Desde el proyecto que usará la skill, configura el servidor **sin clave en la URL**:

```sh
opencode mcp add penpot --url https://design.penpot.app/mcp/stream
opencode mcp auth penpot
opencode mcp list
```

Autoriza la conexión en el navegador cuando Penpot la solicite. Luego, en Penpot Cloud, usa **MCP → Connect** en la pestaña del dashboard o del archivo que el agente vaya a leer. La conexión OAuth del cliente y la conexión de la pestaña son pasos diferentes. Una prueba inicial segura en OpenCode es: «Carga `@experience-design`, ejecuta por MCP `return 1 + 1;` y solo si devuelve `2`, lee el `file_id` y las páginas del archivo conectado; no escribas todavía».

**Compatibilidad observada el 2026-12-01:** OpenCode 2.1.1 falló en `opencode mcp auth penpot` antes del consentimiento OAuth (`JSON Parse error: Unrecognized token '<'`). La alternativa oficial es una clave MCP creada en **Your account → Integrations → MCP Server**. Para que la clave no quede en el repositorio, configura el servidor del proyecto con una variable de entorno (OpenCode sustituye `{env:...}` dentro de la URL; esto se comprobó con `opencode mcp list`):

```json
{
  "mcp": {
    "servers": {
      "penpot": {
        "type": "remote",
        "url": "https://design.penpot.app/mcp/stream?userToken={env:PENPOT_MCP_KEY}",
        "oauth": false
      }
    }
  }
}
```

Guarda `PENPOT_MCP_KEY` fuera del repositorio y hazla llegar al proceso OpenCode; no pegues la URL con clave en prompts, logs ni commits. El instalador **rechaza deliberadamente** una URL con `userToken`; configura esta alternativa aparte. La clave usada durante la prueba tenía caducidad y no forma parte de la skill.

**Puerta de funcionamiento:** antes de crear páginas, pide al agente ejecutar `tools["penpot"].execute_code({code: "return 1 + 1;"})` y comprobar que el resultado sea `2`. `opencode mcp list` conectado y `MCP connected` en la pestaña no bastaron en la prueba Cloud: `execute_code` devolvió un error de compatibilidad de Plugin API (`penpot.waitForSave`), incluso tras recargar y reconectar. En ese estado la creación de UI por MCP **no está verificada** y el agente debe detener las escrituras en Penpot. Consulta [el registro de prueba](references/penpot-resources.md#penpot-cloud-prueba-real-del-2026-12-01).

Si `opencode mcp list` no muestra `penpot` conectado, completa la autenticación desde `/mcps` en OpenCode o repite `opencode mcp auth penpot`. Si MCP no figura en **Integrations**, verifica primero la disponibilidad que muestra esa cuenta; no asumas que pagar es la solución.

Referencias oficiales: [skills de OpenCode](https://opencode.ai/docs/skills/), [servidores MCP de OpenCode](https://opencode.ai/docs/mcp-servers/), [MCP de Penpot](https://help.penpot.app/mcp/) y [Penpot con Docker](https://help.penpot.app/technical-guide/getting-started/docker/).
