# Preparación manual del archivo Penpot

La skill trabaja el flujo funcional en la conversación antes de necesitar Penpot. Tras aceptar esa revisión, el agente propone un nombre para el archivo y solicita una sola preparación manual:

1. Entrar en [Penpot Cloud](https://design.penpot.app) con la cuenta habitual.
2. Para una idea nueva, crear un archivo con el nombre acordado y abrirlo. Para reanudar, abrir el archivo vinculado al caso; no crear otro.
3. En **esa pestaña**, elegir `MCP → Connect` y dejarla abierta mientras el agente trabaja.

La autenticación del cliente OpenCode ante el MCP remoto es distinta de `MCP → Connect` en Penpot. Si OpenCode indica `needs authentication`, completar primero su autorización OAuth con `/mcps` o `opencode mcp auth penpot`. Penpot entrega la clave al cliente durante este proceso; no hace falta generar una clave manual. La persona no tiene que copiar un `file_id` ni `sessionId` en un caso con una sola pestaña conectada. Si hay varias sesiones y no se puede identificar la correcta, usar `MCP → Copy session ID` de la pestaña objetivo.

Después de que la persona avise, el agente ejecuta `execute_code({code: "return 1 + 1;"})`. Solo continúa si devuelve `2`; lee `penpot.currentFile.id`, nombre y páginas, y comprueba que es el archivo esperado. Conserva ese vínculo y la baseline para futuras reanudaciones. `opencode mcp list` conectado por sí solo no demuestra una pestaña activa. Si el preflight falla, informa el error concreto y conserva el trabajo del flujo sin escribir en otro archivo.

Este modo no requiere Playwright, Chrome DevTools MCP ni otro navegador automatizado. Las pruebas de automatización de navegador anteriores fueron exploratorias y no certificaron el recorrido completo en Penpot Cloud.
