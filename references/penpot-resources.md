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

En el laboratorio NextHarness, el servidor MCP respondió en `http://localhost:4401/mcp`, el plugin se instaló desde `http://localhost:3450/plugins/mcp/manifest.json` y un puente local expuso el WebSocket 4402. **Esas direcciones no son valores universales.** En Penpot Cloud, el MCP remoto usa `https://design.penpot.app/mcp/stream`; admite autenticación OAuth o clave MCP según el cliente. La pestaña se conecta desde **MCP → Connect** en el dashboard o en un archivo. En la instalación local se usa el endpoint y manifest del despliegue y se conecta el plugin. En ambos casos, MCP conectado sin sesión de Penpot solo prueba transporte.

En un despliegue propio detrás de Cloudflare Tunnel, el hostname web no sustituye al MCP. El gateway web puede servir el frontend desde Netlify y reenviar API/WebSocket al origen Penpot, pero el servicio MCP debe publicarse aparte: HTTP `4401` para OpenCode y WebSocket `4402` para el plugin. Un `GET /mcp` que devuelve HTML demuestra que la ruta apunta al frontend, no al MCP; el preflight correcto es un `POST` JSON-RPC que responda `text/event-stream`.

El agente se conecta al endpoint MCP configurado, lee `high_level_overview`, consulta la documentación específica con `penpot_api_info` y usa `execute_code`. Si hay más de una sesión, pasa el `sessionId` visible en el plugin. El flujo puede revisarse por conversación antes de conectar Penpot. En una instalación independiente de esta skill, `PENPOT_MCP_URL` permite que `scripts/penpot_reconcile.py` use un endpoint distinto al del laboratorio.

### Penpot Cloud: prueba real del 2026-12-01

En una cuenta Cloud Professional se abrió el archivo `NextHarness · Agenda Cloud MCP` y se conectó su pestaña desde `MCP → Connect`. El menú mostró `MCP connected` y entregó el `session ID` `pvpw3wq5ng`. El cliente remoto autenticó con una clave MCP nueva y `execute_code` funcionó cuando se envió ese `sessionId` explícitamente:

```json
{"sessionId":"<session-id>","code":"return 1 + 1;"}
```

El resultado fue `2`. La misma sesión leyó correctamente el `file_id` `e63fa8e9-7c86-81cf-8009-07e27e556352` y la página `Page 1`. La prueba fue de solo lectura; no se modificó el archivo. La configuración canónica para OpenCode sigue siendo `mcp.penpot.url`; no uses el contenedor histórico `mcp.servers` como formato principal.

La prueba anterior sin `sessionId` devolvía `No Penpot sessions are connected`, aunque el token, el endpoint y el indicador visual de MCP fueran válidos. Eso no indica una clave inválida: indica que la llamada no estaba vinculada a una pestaña conectada. La skill debe tratar el `sessionId` como parte del contexto obligatorio y detener las escrituras si no puede obtenerlo.

La [guía oficial](https://help.penpot.app/mcp/) documenta que cada pestaña conectada tiene una sesión y que el identificador se copia desde el menú MCP. Si hay varias sesiones, el agente debe pedir el identificador de la pestaña objetivo; nunca debe elegir uno arbitrariamente.

**Alternativa comprobada: MCP local con archivo Cloud.** Se ejecutó el paquete oficial `@penpot/mcp@stable` 2.15.4 en la máquina local, se instaló su plugin desde `http://localhost:4400/manifest.json` en el editor de `design.penpot.app` y se conectó el plugin al WebSocket local. OpenCode 2.1.1 apuntó al MCP local y cargó esta skill. `execute_code` devolvió `2`, verificó el `file_id` y creó en otro archivo Cloud un board móvil 390×844 con título, tarjeta «Matemáticas · 09:00» y botón «Añadir tarea». Se releyeron los IDs, nombres, texto y geometría de ocho capas; la pantalla se vio completa y persistió tras recargar el editor. El archivo de prueba permanece en Drafts. El plugin local se retiró después de la prueba.

La ventana del plugin mostró una advertencia: ese MCP estable declara Penpot 2.15.4 y Cloud estaba en Penpot 2.19.5. La UI sencilla funcionó pese al aviso; no se han certificado prototipos, navegación, bibliotecas, exportaciones complejas ni todos los casos de esta skill con esa combinación. En el laboratorio había otro MCP usando el puerto 4402: al arrancar el nuevo servidor con el WebSocket 4412 hubo que compilar su plugin con `WS_URI=ws://localhost:4412`; sin ello el plugin decía «Connected» pero estaba conectado al servidor anterior y OpenCode devolvía «No Penpot plugin instances». Comprueba que el plugin y OpenCode apunten al **mismo servidor** antes de diagnosticar el diseño.

En OpenCode V2, el agente puede disponer de una herramienta JavaScript general llamada `execute`. Esta **no** es el entorno del plugin. Usa el alias MCP del proyecto y pasa el identificador de sesión: `tools["penpot"].execute_code({sessionId: "<session-id>", code: "..."})`. Solo el código dentro de `code` recibe `penpot`, `penpotUtils`, `penpotMgmt` y `storage`. Consultar `typeof penpot` en el `execute` exterior devuelve `undefined` aunque Penpot esté conectado.

## Capacidad exploratoria de creación por MCP

En esta instalación el plugin tiene alcance global. Con una sesión conectada, una lectura MCP confirmó `penpotMgmt !== null`, `workspace.status === "ready"` y que `penpotMgmt.listProjects()` devuelve Drafts (`isDefault: true`). La API de Penpot ofrece `Project.createFile({name})`, `ProjectFile.open()` y `penpotMgmt.openFile(id)`. El manifest del plugin incluye `content:read` y `content:write`. **La creación efectiva desde OpenCode sigue pendiente de una prueba**, así que verifica el resultado y reporta errores en vez de afirmar que ya funciona de punta a punta.

Esta capacidad se exploró, pero no forma parte del modo operativo actual de la skill. La persona crea y abre el archivo objetivo en Penpot Cloud y conecta esa pestaña. El agente lee y conserva su `file_id` antes de añadir páginas o componentes; nunca usa otro archivo abierto por omisión. Las APIs de `penpotMgmt` documentadas arriba quedan como antecedente para una futura automatización opcional.

La Wireframe library se importó como `Wireframing kit v1.1` en Drafts y se verificaron 66 componentes. En una copia de prueba, la instancia conservó referencia de componente y el rectángulo libre careció de ella. Busca en el equipo del usuario la biblioteca disponible antes de elegir componentes; el kit del laboratorio no está incluido en la instalación de la skill.

Fuentes: [bibliotecas](https://help.penpot.app/user-guide/design-systems/libraries/), [componentes](https://help.penpot.app/user-guide/design-systems/components/), [MCP](https://help.penpot.app/mcp/).
