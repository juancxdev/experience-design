---
name: experience-design
description: Crear una experiencia desde una idea o retomar un diseño propio ya plasmado en Penpot para revisarlo, modificarlo y llevarlo a implementación. Usa componentes y decisiones trazables.
---

# Diseño de experiencia con Penpot

Esta skill coordina conversación, decisiones y trabajo visual. Penpot es el editor; el agente ayuda a estructurar y, cuando esté conectado mediante MCP, a leer o modificar el archivo. No crea un editor alternativo.

## Elegir punto de entrada

- **Idea nueva:** el usuario trae un objetivo o descripción sin diseño previo. Construye primero el flujo funcional revisable y su modelo de experiencia; luego crea en Penpot las etapas que el trabajo necesita. Conserva IDs estables desde el primer artefacto. Si el flujo aún no tiene aceptación humana, las pantallas son exploratorias y se etiquetan como tales.
- **Retomar un Penpot creado con esta skill:** localiza el contrato de experiencia, el vínculo de archivo/páginas y la última captura de Penpot. Lee el archivo actual mediante MCP y compáralo con esa captura **antes de escribir**. Reutiliza los IDs de `nextharness.element_id`, decisiones y componentes; trabaja solo en pantallas y estados afectados. Un archivo abierto con el mismo nombre no prueba identidad: verifica su `file_id`. Lee [reanudación y cambios](references/resume-penpot.md) para este modo.

Si el usuario ya dispone de un diseño externo sin esos IDs, no lo trates como una reanudación certificada. La importación de Figma u otras herramientas queda fuera de estos dos modos.

## Inicio desde Codex u OpenCode

La instalación por proyecto y las opciones de Penpot están en [INSTALACION.md](INSTALACION.md). Cargar esta skill no certifica por sí solo la sesión MCP. Antes de diagnosticar, usa [la guía de conexión](references/penpot-resources.md).

**Comprobación antes de escribir en Penpot:** después de conectar la pestaña, llama `execute_code` con `code: "return 1 + 1;"` y exige que el resultado real sea `2`. Un transporte conectado, documentación estática disponible o una llamada que devuelve texto `Tool execution failed` no pasan esta prueba, aunque la herramienta exterior indique éxito. Si falla, detén toda escritura en Penpot, conserva el flujo y las decisiones ya trabajadas, y comunica el error con el `file_id` esperado. No pidas crear otro archivo ni repitas la misma escritura. En Cloud distingue [MCP remoto y MCP local conectado a un archivo Cloud](references/penpot-resources.md#penpot-cloud-prueba-real-del-2026-12-01); el primero falló en la prueba del 2026-12-01, el segundo creó y releyó una UI.

**Si el usuario exige el MCP remoto oficial de Penpot Cloud**, no consideres el MCP local una solución equivalente ni cambies de servidor por iniciativa propia. Con Penpot Cloud 2.19.5 la prueba remota quedó bloqueada por una API que el plugin MCP exige y esa versión no expone. Mantén el estado «bloqueado para diseño remoto» hasta verificar de nuevo la ejecución real tras una actualización de Penpot Cloud o de su servidor MCP. Se puede trabajar en el flujo y contrato fuera de Penpot, pero no presentar pantallas como creadas en Cloud por MCP remoto.

**OpenCode:** su herramienta JavaScript `execute` orquesta llamadas a herramientas, pero no contiene las variables del plugin de Penpot. Usa el alias MCP configurado para el proyecto (el instalador lo llama `penpot`): `await tools["penpot"].execute_code({code: "return {file_id: penpot.currentFile.id, pages: penpot.currentFile.pages.map(p => p.name)};"})`. Las variables `penpot`, `penpotUtils` y `penpotMgmt` existen **solo dentro de `code`**. Si falla esa llamada anidada, distingue transporte, sesión del plugin y archivo activo. La respuesta estática de `high_level_overview` no demuestra sesión. Si hay varias sesiones, usa el `sessionId` visible en el plugin; nunca inventes uno.

**Archivo nuevo:** después de la aceptación explícita del flujo, comprueba si hay sesión y si `penpotMgmt` está disponible dentro de `execute_code`. Elige el proyecto correcto, busca archivos existentes antes de crear uno y usa `Project.createFile({name})`. Abre el archivo nuevo, relee `penpot.currentFile.id` y confirma que coincide antes de dibujar. No uses el archivo que estaba abierto como destino implícito. Si falla, informa el error exacto; la persona no tiene que crear el archivo por defecto.

**Conexión inicial:** el MCP HTTP activo no equivale a una sesión de Penpot. En Penpot Cloud con MCP remoto puede conectarse la pestaña del **dashboard** desde el menú MCP para que el agente cree el archivo; al abrirlo, verifica `file_id`. En modo local se conecta el plugin desde la pestaña Penpot. Si el agente dispone de control de navegador autorizado, realiza ese paso; de lo contrario, pide únicamente la conexión correspondiente. Una reconexión no exige rehacer el flujo ni crear otro archivo.

**Preguntas:** separa decisiones que cambian el comportamiento de elecciones visuales reversibles. Propón valores razonables para color, pantalla representativa, espaciado y textos provisionales, etiquétalos como propuestas y avanza hasta una revisión concreta. Agrupa las decisiones funcionales realmente bloqueantes en una sola consulta. No pidas permiso para escribir los artefactos del caso ni repitas aprobaciones ya dadas. La aceptación explícita del flujo sí se necesita antes de proyectarlo como diseño aprobado; la aprobación del mockup no aprueba automáticamente el prototipo.

## Etapas y decisiones

1. **Flujo:** describe pantallas o pasos, acciones, condiciones, destinos y resultados. Una frase como «tras el login va a Home» se representa con su condición de éxito; los fallos o destinos desconocidos quedan abiertos. Muéstralo en texto o diagrama sencillo. No pidas al usuario que abra Penpot para entender el recorrido.
2. **Revisión del flujo:** escucha correcciones y no avances a bocetos hasta que la persona acepte el recorrido concreto. Registra la revisión aceptada y las preguntas pendientes en un artefacto del proyecto. Un valor `approved` en un archivo o una flecha dibujada no sustituyen esa decisión.
3. **Boceto opcional:** si la idea aún es ambigua, usa un mapa simple o componentes de «Whiteboarding Kit» para discutir el recorrido. Si ya es clara, pasa directamente al wireframe. No conviertas el boceto en una etapa obligatoria.
4. **Wireframe navegable:** fija aquí `entry`, pantallas/estados, controles con `element_id` y `action_id`, condiciones, destinos, retornos y salidas. Guarda `navigation.json`, valídalo con `scripts/wireframe_navigation.py` y crea los boards neutros en Penpot con la «Wireframe library» u otra biblioteca adecuada. **Antes de reutilizar controles con texto, comprueba que sus componentes empleen Flex/Grid y que se adapten a etiquetas largas; corrige los que recorten contenido.** Enlaza los controles, establece el flow principal y entradas de escenario, y recorre la ruta principal en View mode. Muestra la navegación al usuario para corregirla y aceptar esa revisión **antes del mockup**. Un control sin destino queda señalado como aplazado, no se presenta como funcional. Lee [navegación](references/wireframe-navigation.md) y [calidad de layout](references/layout-quality.md).
5. **Mockup:** reutiliza un sistema de diseño ya presente en el proyecto o evalúa «Penpot Design System | Pencil». Usa «Design tokens starter kit» si se necesitan tokens. Propón una pantalla representativa antes de extender la dirección visual. Copia del wireframe aceptado la entrada, IDs, acciones, condiciones y destinos; cambia la presentación. **Cada componente reutilizable con texto variable debe conservar Flex/Grid, sizing apropiado, padding y separación tras la sustitución. Ensaya textos cortos/largos y anchos pertinentes, exporta o abre las pantallas y corrige todo recorte antes de extender el diseño.** Si surge una modificación funcional, revisa `navigation.json` y el wireframe primero. No inventes la navegación al llegar al mockup. Sigue [la puerta de layout](references/layout-quality.md).
6. **Revisión:** compara el mockup con el flujo y el wireframe por pantalla, estado y acción. Deja visibles las inferencias y divergencias. Repite la inspección de layout tras cambios de texto, tipografía o componente; registra los hallazgos por pantalla. No declares aprobada una etapa con contenido cortado. Un cambio visual no debe cambiar silenciosamente el comportamiento.
7. **Prototipo del mockup:** proyecta la navegación ya aceptada del wireframe, no la redefinas aquí. Conserva la entrada canónica (`entry_screen_id`, `page_id`, `board_id`, `flow_name`) y los escenarios. Comprueba que View mode abra en la entrada y que los clics de la ruta principal funcionen después de sustituir componentes; el primer board del visor puede diferir del comienzo de un flow. Guarda un enlace de prueba. Comprueba que el board de pantalla no reciba accidentalmente interacciones ni pierda su ID. Una lectura estructural de interacciones no demuestra que los clics funcionen. Usa [la guía de prototipos](references/prototype-verification.md).

Lee [la guía de recursos y conexión](references/penpot-resources.md) al usar Penpot. El modelo y sus límites están en [OPERATING-MODEL.md](OPERATING-MODEL.md).

Antes de iniciar un caso real, lee [el modelo operativo](OPERATING-MODEL.md): define qué artefacto conserva el significado, cómo se pasa entre etapas, cómo se interpretan cambios directos en Penpot y qué partes todavía requieren validación. No presentes la conexión MCP como prueba de todo el pipeline.

El destino de implementación se elige según el proyecto. Un traspaso a Flutter u otra tecnología requiere estados, acciones, componentes, recursos y reglas explícitos; no se presupone conversión automática desde Penpot.

## Alcance verificable

El experimento local recorrió flujo, wireframes, mockups, prototipo y una implementación Flutter asistida. Demuestra una ruta dirigida por agente, no una conversión general certificada. Mantén separados los hechos observados, las propuestas visuales y la aprobación de la persona.
