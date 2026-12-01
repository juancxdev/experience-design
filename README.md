# experience-design

Skill para pasar de una idea a un **wireframe con navegación definida**, mockup y prototipo en Penpot. El boceto previo es opcional. La navegación se guarda en `navigation.json`, se valida y se revisa antes del mockup. Los componentes reutilizables con texto deben usar layout flexible y pasar una inspección de recortes antes de propagarse.

## Instalación rápida en OpenCode

Clona este repositorio y, desde la carpeta de tu proyecto, ejecuta:

```sh
python3 /ruta/al/clone/scripts/install.py --project .
```

OpenCode detecta `.opencode/skills/experience-design/SKILL.md` en el proyecto. Carga la skill con `@experience-design`.

Si ya conoces la URL MCP de Penpot, agrega `--mcp-url https://tu-penpot.example/mcp/stream` al comando; el instalador añadirá `mcp.servers.penpot` al `opencode.json` del proyecto. Sin esa opción, instala **solo la skill** y deja la configuración MCP existente intacta. La conexión de la pestaña de Penpot sigue siendo un paso propio de Penpot.

Lee [INSTALACION.md](INSTALACION.md) para el recorrido desde GitHub, alternativas Cloud/local y comprobaciones. El [ejemplo de contrato de navegación](references/navigation.example.json) muestra lo que debe quedar definido en el wireframe.
