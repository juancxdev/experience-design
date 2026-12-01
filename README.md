# experience-design

Skill para pasar de una idea a un **wireframe con navegación definida**, mockup y prototipo en Penpot. El boceto previo es opcional. La navegación se guarda en `navigation.json`, se valida y se revisa antes del mockup. Los componentes reutilizables con texto deben usar layout flexible y pasar una inspección de recortes antes de propagarse.

**Estado del requisito Penpot Cloud + MCP remoto oficial (2026-12-01): bloqueado.** Se verificó la conexión al servidor y a un archivo, pero `execute_code` falló antes de leer o escribir por incompatibilidad entre el plugin MCP remoto y la Plugin API de Penpot Cloud 2.19.5. La pantalla de prueba creada con un MCP instalado localmente no valida este requisito. La skill debe detener el trabajo visual remoto hasta que el preflight `return 1 + 1;` devuelva `2`. [Diagnóstico](references/penpot-resources.md#penpot-cloud-prueba-real-del-2026-12-01).

## Instalación rápida en OpenCode

Clona este repositorio y, desde la carpeta de tu proyecto, ejecuta:

```sh
python3 /ruta/al/clone/scripts/install.py --project .
```

OpenCode detecta `.opencode/skills/experience-design/SKILL.md` en el proyecto. Carga la skill con `@experience-design`.

Si ya conoces la URL MCP de Penpot, agrega `--mcp-url https://tu-penpot.example/mcp/stream` al comando; el instalador añadirá `mcp.servers.penpot` al `opencode.json` del proyecto. Sin esa opción, instala **solo la skill** y deja la configuración MCP existente intacta. La conexión de la pestaña de Penpot sigue siendo un paso propio de Penpot.

Lee [INSTALACION.md](INSTALACION.md) para el recorrido desde GitHub, alternativas Cloud/local y comprobaciones. El [ejemplo de contrato de navegación](references/navigation.example.json) muestra lo que debe quedar definido en el wireframe.
