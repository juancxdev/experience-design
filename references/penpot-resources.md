# Recursos Penpot para el módulo

Inventario verificado el 2026-11-30 en un laboratorio local de Penpot. Ver un elemento en el catálogo no significa que ya esté instalado o compartido en el equipo. Para una instalación nueva, sigue [INSTALACION.md](../INSTALACION.md) y la [guía oficial de MCP](https://help.penpot.app/mcp/).

| Necesidad | Recurso mostrado por Penpot | Uso inicial |
|---|---|---|
| Componentes neutros para bocetos | Wireframe library | Inspeccionar sus componentes reales y reutilizar instancias. |
| Mapa visual e ideación | Whiteboarding Kit | Evaluar sus piezas para expresar pasos y conexiones. |
| Navegación clicable | Prototype template | Consultar ejemplos de pantallas y conexiones. |
| Diseño visual | Penpot Design System \| Pencil | Evaluar componentes, variantes y estilos antes de crear otros. |
| Tokens | Design tokens starter kit | Reutilizar si no existe un sistema vigente en el proyecto. |
| UI móvil neutra | Black & White Mobile Templates | Evaluar si el producto es móvil. |

Penpot permite publicar un archivo como biblioteca compartida y conectar esa biblioteca a otros archivos del mismo equipo. Una instancia conserva vínculo con su componente principal, salvo que se separe o pierda ese vínculo. La biblioteca puede aportar una pista de tipo semántico, pero su nombre y anatomía deben inspeccionarse antes de mapearlos a `button`, `input` o `container`. Los tokens pueden provenir de la biblioteca conectada; una elección de fuente por archivo evita duplicar valores manualmente.

## Conexión del agente

En el laboratorio NextHarness, el servidor MCP respondió en `http://localhost:4401/mcp`, el plugin se instaló desde `http://localhost:3450/plugins/mcp/manifest.json` y un puente local expuso el WebSocket 4402. **Esas direcciones no son valores universales.** En Penpot Cloud, el MCP remoto usa `https://design.penpot.app/mcp/stream` con OAuth; la pestaña se conecta desde **MCP → Connect** en el dashboard o en un archivo. En la instalación local se usa el endpoint y manifest del despliegue y se conecta el plugin. En ambos casos, MCP conectado sin sesión de Penpot solo prueba transporte.

El agente se conecta al endpoint MCP configurado, lee `high_level_overview`, consulta la documentación específica con `penpot_api_info` y usa `execute_code`. Si hay más de una sesión, pasa el `sessionId` visible en el plugin. El flujo puede revisarse por conversación antes de conectar Penpot. En una instalación independiente de esta skill, `PENPOT_MCP_URL` permite que `scripts/penpot_reconcile.py` use un endpoint distinto al del laboratorio.

En OpenCode V2, el agente puede disponer de una herramienta JavaScript general llamada `execute`. Esta **no** es el entorno del plugin. Usa el alias MCP del proyecto; con el instalador es `tools["penpot"].execute_code({code: "..."})`. Solo el código dentro de `code` recibe `penpot`, `penpotUtils`, `penpotMgmt` y `storage`. Consultar `typeof penpot` en el `execute` exterior devuelve `undefined` aunque Penpot esté conectado.

## Crear un archivo sin pedir al usuario que lo dibuje

En esta instalación el plugin tiene alcance global. Con una sesión conectada, una lectura MCP confirmó `penpotMgmt !== null`, `workspace.status === "ready"` y que `penpotMgmt.listProjects()` devuelve Drafts (`isDefault: true`). La API de Penpot ofrece `Project.createFile({name})`, `ProjectFile.open()` y `penpotMgmt.openFile(id)`. El manifest del plugin incluye `content:read` y `content:write`. **La creación efectiva desde OpenCode sigue pendiente de una prueba**, así que verifica el resultado y reporta errores en vez de afirmar que ya funciona de punta a punta.

Secuencia para el agente tras aceptar el flujo: conectar el plugin a cualquier pestaña Penpot del equipo; consultar `penpotMgmt`; elegir el proyecto correcto; comprobar si el nombre de destino ya existe; crear el archivo nuevo; conservar su `file_id`; abrirlo; verificar que `penpot.currentFile.id` coincide antes de añadir páginas o componentes. Si la apertura reinicia la conexión, esperar a que el plugin vuelva a mostrar `Connected` y repetir la lectura. Nunca crear el prototipo en el archivo anterior por omisión. La conexión inicial del plugin es una operación de navegador; si el agente no tiene control de navegador, la única acción manual solicitada al usuario es **conectar el plugin**, no crear el archivo.

La Wireframe library se importó como `Wireframing kit v1.1` en Drafts y se verificaron 66 componentes. En una copia de prueba, la instancia conservó referencia de componente y el rectángulo libre careció de ella. Busca en el equipo del usuario la biblioteca disponible antes de elegir componentes; el kit del laboratorio no está incluido en la instalación de la skill.

Fuentes: [bibliotecas](https://help.penpot.app/user-guide/design-systems/libraries/), [componentes](https://help.penpot.app/user-guide/design-systems/components/), [MCP](https://help.penpot.app/mcp/).
