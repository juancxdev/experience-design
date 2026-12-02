# experience-design

Skill para pasar de una idea a un **flujo visible en el chat y guardado en `FLOW.md`**, luego a un wireframe con navegación definida, mockup y prototipo en Penpot. `STATUS.md` conserva la etapa y sus evidencias para continuar sin repetir instrucciones. El boceto previo es opcional. La navegación se guarda en `navigation.json`, se valida y se revisa antes del mockup. Los componentes reutilizables con texto deben usar layout flexible y pasar una inspección de recortes antes de propagarse.

**Estado Penpot Cloud + MCP remoto (2026-12-01): preflight aprobado.** La conexión funciona cuando el agente usa el `session ID` de la pestaña conectada junto con el token MCP. La skill debe detener el trabajo si `execute_code` no devuelve `2` o si no puede identificar la sesión y el `file_id`. [Diagnóstico y procedimiento](references/penpot-resources.md#penpot-cloud-prueba-real-del-2026-12-01).

## Instalación rápida en OpenCode

Clona este repositorio y, desde la carpeta de tu proyecto, ejecuta:

```sh
python3 /ruta/al/clone/scripts/install.py --project .
```

OpenCode detecta `.opencode/skills/experience-design/SKILL.md` en el proyecto. Carga la skill con `@experience-design`.

Si ya conoces la URL MCP de Penpot, agrega `--mcp-url https://tu-penpot.example/mcp/stream` al comando; el instalador añadirá `mcp.penpot` al `opencode.json` del proyecto, que es el formato que OpenCode 2.1.x reconoce. Si encuentra el formato antiguo `mcp.servers`, lo migra conservando los demás servidores. Sin esa opción, instala **solo la skill** y deja la configuración MCP existente intacta. La conexión de la pestaña de Penpot sigue siendo un paso propio de Penpot.

Lee [INSTALACION.md](INSTALACION.md) para el recorrido desde GitHub, alternativas Cloud/local y comprobaciones. El [ejemplo de contrato de navegación](references/navigation.example.json) muestra lo que debe quedar definido en el wireframe.

Para impartir un taller con prompts y pasos de participante, usa [GUIA-TALLER.md](GUIA-TALLER.md).

Una vez instalada y conectado el MCP de Penpot, el usuario puede escribir una petición natural como «Tengo una idea para una agenda académica móvil y quiero convertirla en un diseño». La skill propone el flujo y espera su revisión. Cuando llegue el momento de diseñar, solicita crear y abrir un archivo en Penpot Cloud y pulsar `MCP → Connect` en esa pestaña. El agente ejecuta internamente el preflight, verifica el archivo y continúa con wireframe, mockup y prototipo.

Para reanudar, basta abrir y conectar el archivo ya vinculado; no se crea uno nuevo. No hace falta instalar un navegador MCP. [Preparación manual](references/penpot-manual-setup.md).
