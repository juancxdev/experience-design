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

El agente se conecta al endpoint MCP configurado, lee `high_level_overview`, consulta la documentación específica con `penpot_api_info` y usa `execute_code`. Si hay más de una sesión, pasa el `sessionId` visible en el plugin. El flujo puede revisarse por conversación antes de conectar Penpot. En una instalación independiente de esta skill, `PENPOT_MCP_URL` permite que `scripts/penpot_reconcile.py` use un endpoint distinto al del laboratorio.

### Penpot Cloud: prueba real del 2026-12-01

En una cuenta Cloud Professional se creó un archivo vacío de prueba y se conectó su pestaña: el menú mostró `MCP connected`. OpenCode 2.1.1 cargó esta skill y mostró `penpot connected` usando la URL con clave MCP. También se verificó que OpenCode sustituye `{env:PENPOT_MCP_KEY}` dentro de `mcp.servers.penpot.url`, sin guardar la clave en el JSON del proyecto. La clave de esta prueba se revocó y el archivo vacío se movió a eliminados al terminar.

Con el **MCP remoto de Cloud**, la prueba de ejecución **falló**: `execute_code({code: "return 1+1;"})` devolvió `The connected Penpot build is missing Plugin API support that this MCP plugin needs (for example penpot.waitForSave), or the MCP plugin is too new for that Penpot`. Se reprodujo tras recargar el editor y reconectar la pestaña. Por tanto, en esa fecha no se pudo leer la estructura activa ni crear una UI por el MCP **remoto** en esta cuenta Cloud. `high_level_overview` y `penpot_api_info` sí respondieron, pero son documentación estática.

El [manejador oficial de `execute_code`](https://github.com/penpot/penpot/blob/develop/mcp/packages/plugin/src/task-handlers/ExecuteCodeTaskHandler.ts) comprueba `penpot.flags` y `penpot.waitForSave` **antes de ejecutar el código solicitado**. El método `waitForSave` entró en el frontend con el [commit del 2026-11-17](https://github.com/penpot/penpot/commit/73e7815817a0a5a928d6dfcf90a6949ecf91e6b3). Al inspeccionar la etiqueta 2.19.5 del repositorio oficial, `frontend/src/app/plugins/api.cljs` todavía no expone ese método; el editor Cloud de la prueba informó versión 2.19.5. Esto explica el fallo observado como **incompatibilidad entre el plugin MCP servido y la API del editor Cloud**. No se verificó el SHA exacto del despliegue remoto: la conclusión de versiones es una inferencia a partir del error, del código oficial y de la versión visible. La corrección exige una combinación compatible publicada por Penpot; no depende de renovar la clave, cambiar el prompt o reinstalar esta skill.

En el mismo entorno, `opencode mcp auth penpot` falló con `JSON Parse error: Unrecognized token '<'` antes de abrir el consentimiento OAuth. Codex CLI 0.171.0-alpha.13.2 también falló al registrar OAuth (`HTTP 405`). La [guía oficial](https://help.penpot.app/mcp/) documenta OAuth y clave MCP como rutas válidas; estos fallos son observaciones de los clientes/versiones probados, no una limitación universal. Si el cliente falla con OAuth, usa la clave solo en un almacén seguro o variable de entorno y comprueba `execute_code` antes de empezar el diseño. Si aparece el error de `waitForSave`, detén las escrituras en Penpot; recargar y reconectar una vez es una comprobación razonable, pero repetir la misma llamada no la arregló en esta prueba.

**Alternativa comprobada: MCP local con archivo Cloud.** Se ejecutó el paquete oficial `@penpot/mcp@stable` 2.15.4 en la máquina local, se instaló su plugin desde `http://localhost:4400/manifest.json` en el editor de `design.penpot.app` y se conectó el plugin al WebSocket local. OpenCode 2.1.1 apuntó al MCP local y cargó esta skill. `execute_code` devolvió `2`, verificó el `file_id` y creó en otro archivo Cloud un board móvil 390×844 con título, tarjeta «Matemáticas · 09:00» y botón «Añadir tarea». Se releyeron los IDs, nombres, texto y geometría de ocho capas; la pantalla se vio completa y persistió tras recargar el editor. El archivo de prueba permanece en Drafts. El plugin local se retiró después de la prueba.

La ventana del plugin mostró una advertencia: ese MCP estable declara Penpot 2.15.4 y Cloud estaba en Penpot 2.19.5. La UI sencilla funcionó pese al aviso; no se han certificado prototipos, navegación, bibliotecas, exportaciones complejas ni todos los casos de esta skill con esa combinación. En el laboratorio había otro MCP usando el puerto 4402: al arrancar el nuevo servidor con el WebSocket 4412 hubo que compilar su plugin con `WS_URI=ws://localhost:4412`; sin ello el plugin decía «Connected» pero estaba conectado al servidor anterior y OpenCode devolvía «No Penpot plugin instances». Comprueba que el plugin y OpenCode apunten al **mismo servidor** antes de diagnosticar el diseño.

En OpenCode V2, el agente puede disponer de una herramienta JavaScript general llamada `execute`. Esta **no** es el entorno del plugin. Usa el alias MCP del proyecto; con el instalador es `tools["penpot"].execute_code({code: "..."})`. Solo el código dentro de `code` recibe `penpot`, `penpotUtils`, `penpotMgmt` y `storage`. Consultar `typeof penpot` en el `execute` exterior devuelve `undefined` aunque Penpot esté conectado.

## Crear un archivo sin pedir al usuario que lo dibuje

En esta instalación el plugin tiene alcance global. Con una sesión conectada, una lectura MCP confirmó `penpotMgmt !== null`, `workspace.status === "ready"` y que `penpotMgmt.listProjects()` devuelve Drafts (`isDefault: true`). La API de Penpot ofrece `Project.createFile({name})`, `ProjectFile.open()` y `penpotMgmt.openFile(id)`. El manifest del plugin incluye `content:read` y `content:write`. **La creación efectiva desde OpenCode sigue pendiente de una prueba**, así que verifica el resultado y reporta errores en vez de afirmar que ya funciona de punta a punta.

Secuencia para el agente tras aceptar el flujo: conectar el plugin a cualquier pestaña Penpot del equipo; consultar `penpotMgmt`; elegir el proyecto correcto; comprobar si el nombre de destino ya existe; crear el archivo nuevo; conservar su `file_id`; abrirlo; verificar que `penpot.currentFile.id` coincide antes de añadir páginas o componentes. Si la apertura reinicia la conexión, esperar a que el plugin vuelva a mostrar `Connected` y repetir la lectura. Nunca crear el prototipo en el archivo anterior por omisión. La conexión inicial del plugin es una operación de navegador; si el agente no tiene control de navegador, la única acción manual solicitada al usuario es **conectar el plugin**, no crear el archivo.

La Wireframe library se importó como `Wireframing kit v1.1` en Drafts y se verificaron 66 componentes. En una copia de prueba, la instancia conservó referencia de componente y el rectángulo libre careció de ella. Busca en el equipo del usuario la biblioteca disponible antes de elegir componentes; el kit del laboratorio no está incluido en la instalación de la skill.

Fuentes: [bibliotecas](https://help.penpot.app/user-guide/design-systems/libraries/), [componentes](https://help.penpot.app/user-guide/design-systems/components/), [MCP](https://help.penpot.app/mcp/).
