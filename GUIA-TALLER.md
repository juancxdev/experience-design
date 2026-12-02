# Guía rápida del taller: OpenCode + Penpot

Abre **tu proyecto** en OpenCode y entra a [Penpot Cloud](https://design.penpot.app) con tu cuenta. Copia los prompts en orden. Cambia el ejemplo de agenda académica por tu propia idea si lo prefieres.

## 1. Instalar la skill

> Instala en este proyecto la skill `experience-design` desde `https://github.com/juancxdev/experience-design`. Si esta carpeta aún no es un proyecto Git, inicialízala. Revisa el instalador de la skill y configura el MCP oficial de Penpot Cloud para este proyecto. Comprueba que OpenCode detecte la skill y el servidor. No cambies mi configuración global ni me pidas una clave MCP manual. Si Penpot solicita autorización, indícame cómo completarla. No empieces a diseñar todavía.

**Qué hace:** OpenCode prepara la skill y la conexión con Penpot. Si aparece una página de autorización, inicia sesión y pulsa **Allow access**. Esto se hace normalmente una vez.

## 2. Plantear la idea

> Carga `@experience-design`. Quiero una agenda académica móvil para estudiantes: ver el horario de hoy, consultar tareas, añadir una tarea y marcarla como completada. Ayúdame a plasmar esta idea.

**Qué hace:** la skill genera el flujo como primera entrega, lo muestra en el chat y lo guarda en un documento técnico `FLOW.md`. Todavía no necesitas crear un archivo en Penpot.

Si quieres corregirlo, escribe algo como:

> Cambia el flujo: la primera pantalla debe ser «Hoy» y, si no hay tareas, muestra un mensaje con la acción «Añadir tarea».

## 3. Aprobar el flujo

> Acepto este flujo. Continúa con el diseño.

**Qué hace:** la skill registra la revisión aceptada, identifica la siguiente etapa y te indica el nombre del archivo de Penpot cuando lo necesite. Puedes seguir corrigiendo antes de enviar este prompt.

## 4. Conectar el archivo

En Penpot Cloud, **crea el archivo** con el nombre indicado, **ábrelo** y pulsa **MCP → Connect** en esa pestaña. Déjala abierta. Luego escribe:

> Ya creé, abrí y conecté el archivo en Penpot. Continúa.

**Qué hace:** la skill comprueba la sesión y el archivo y, como el flujo ya fue aceptado, crea el wireframe navegable. Tú solo realizas la conexión en Penpot.

## 5. Pasar al mockup

Cuando hayas revisado y aceptado la navegación del wireframe:

> Acepto esta navegación. Continúa.

**Qué hace:** la skill pasa al mockup y te muestra una pantalla de muestra antes de aplicar el estilo a todas las pantallas.

## 6. Crear y revisar el prototipo

Si te gusta la pantalla de muestra:

> Acepto este estilo. Continúa hasta tener el prototipo y muéstrame cómo probarlo.

**Qué hace:** la skill extiende el mockup y comprueba la primera pantalla y el recorrido principal del prototipo.

## Si vuelves otro día

Abre **el mismo archivo** de Penpot y pulsa **MCP → Connect**. Después usa:

> Carga `@experience-design`. Quiero continuar el diseño que hicimos con esta skill. Ya abrí y conecté el mismo archivo en Penpot. Quiero modificar [describe aquí el cambio].

**Qué hace:** el agente retoma el diseño y comprueba su identidad antes de modificarlo.

Si algo no conecta, pide al agente: «Diagnostica la conexión de Penpot y dime cuál es el único paso que debo hacer». No generes ni compartas una clave MCP por defecto.
