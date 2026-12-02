# Guía rápida del taller: OpenCode + Penpot

Abre **tu proyecto** en OpenCode y entra a [Penpot Cloud](https://design.penpot.app) con tu cuenta. Copia los prompts en orden. Cambia el ejemplo de agenda académica por tu propia idea si lo prefieres.

## 1. Instalar la skill para validar la idea

Esta primera skill ayuda a darle forma a la idea antes de diseñar la app. Incluye un comité que critica la propuesta y un panel simulado de compradores que analiza quién compraría, quién no, qué objeciones tendría y qué podría cambiar su decisión. Es una simulación para descubrir riesgos y mejorar el planteamiento; no sustituye entrevistas con usuarios reales ni demuestra que el negocio funcionará.

> Instala en este proyecto las skills de validación desde `https://github.com/Jakeschincariol/founder-skill`. Usa una instalación local dentro de `.claude/skills/` para que OpenCode pueda detectarlas. No cambies mi configuración global. Comprueba que estén disponibles `founder-board` y `founder-consumer`.

**Qué hace:** instala las skills `founder-*` en el proyecto. No requiere instalar paquetes con `pip`; el repositorio indica que necesita Python 3.8 o superior. OpenCode detecta skills compatibles ubicadas en `.claude/skills/`.

### Validar la idea antes de diseñar

> Carga la skill `founder-board`. Mi idea es una app móvil para estudiantes universitarios que organiza cursos, tareas y fechas de entrega. Evalúala con una mirada crítica: problema, usuario, diferenciación, riesgos y condiciones que tendría que cumplir para que valga la pena construirla. Guarda el resultado en `founder/idea.md`.

Después ejecuta una primera validación rápida con compradores simulados:

> Carga la skill `founder-consumer --quick`. Usa como cliente objetivo a estudiantes universitarios. Analiza esta idea: una app móvil para organizar cursos, tareas y fechas de entrega. Muestra quién compraría, quién no, las principales objeciones y qué tendría que cambiar para aumentar el interés. Guarda los resultados en la carpeta `founder/`.

**Qué hace:** `founder-board` convierte la idea en una propuesta más clara y señala riesgos. `founder-consumer --quick` simula compradores con distintos hábitos, ingresos y objeciones. Usa el resultado para ajustar el problema y el alcance de la app antes de pasar al diseño.

**Importante:** los compradores son agentes simulados. Sus porcentajes y respuestas son señales para formular mejores preguntas, no datos de mercado ni testimonios.

## 2. Instalar la skill de diseño

> Instala en este proyecto la skill `experience-design` desde `https://github.com/juancxdev/experience-design`. Si esta carpeta aún no es un proyecto Git, inicialízala. Revisa el instalador de la skill y configura el MCP oficial de Penpot Cloud para este proyecto. Comprueba que OpenCode detecte la skill y el servidor. No cambies mi configuración global ni me pidas una clave MCP manual. Si Penpot solicita autorización, indícame cómo completarla. No empieces a diseñar todavía.

**Qué hace:** OpenCode prepara la skill y la conexión con Penpot. Si aparece una página de autorización, inicia sesión y pulsa **Allow access**. Esto se hace normalmente una vez.

## 3. Plantear la idea

> Carga `@experience-design`. Quiero una agenda académica móvil para estudiantes: ver el horario de hoy, consultar tareas, añadir una tarea y marcarla como completada. Ayúdame a plasmar esta idea.

**Qué hace:** la skill genera el flujo como primera entrega, lo muestra en el chat y lo guarda en un documento técnico `FLOW.md`. Todavía no necesitas crear un archivo en Penpot.

Si quieres corregirlo, escribe algo como:

> Cambia el flujo: la primera pantalla debe ser «Hoy» y, si no hay tareas, muestra un mensaje con la acción «Añadir tarea».

## 4. Aprobar el flujo

> Acepto este flujo. Continúa con el diseño.

**Qué hace:** la skill registra la revisión aceptada, identifica la siguiente etapa y te indica el nombre del archivo de Penpot cuando lo necesite. Puedes seguir corrigiendo antes de enviar este prompt.

## 5. Conectar el archivo

En Penpot Cloud, **crea el archivo** con el nombre indicado, **ábrelo** y pulsa **MCP → Connect** en esa pestaña. Déjala abierta. Luego escribe:

> Ya creé, abrí y conecté el archivo en Penpot. Continúa.

**Qué hace:** la skill comprueba la sesión y el archivo y, como el flujo ya fue aceptado, crea el wireframe navegable. Tú solo realizas la conexión en Penpot.

## 6. Pasar al mockup

Cuando hayas revisado y aceptado la navegación del wireframe:

> Acepto esta navegación. Continúa.

**Qué hace:** la skill pasa al mockup y te muestra una pantalla de muestra antes de aplicar el estilo a todas las pantallas.

## 7. Crear y revisar el prototipo

Si te gusta la pantalla de muestra:

> Acepto este estilo. Continúa hasta tener el prototipo y muéstrame cómo probarlo.

**Qué hace:** la skill extiende el mockup y comprueba la primera pantalla y el recorrido principal del prototipo.

## Si vuelves otro día

Abre **el mismo archivo** de Penpot y pulsa **MCP → Connect**. Después usa:

> Carga `@experience-design`. Quiero continuar el diseño que hicimos con esta skill. Ya abrí y conecté el mismo archivo en Penpot. Quiero modificar [describe aquí el cambio].

**Qué hace:** el agente retoma el diseño y comprueba su identidad antes de modificarlo.

Si algo no conecta, pide al agente: «Diagnostica la conexión de Penpot y dime cuál es el único paso que debo hacer». No generes ni compartas una clave MCP por defecto.
