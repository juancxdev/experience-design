# Flujo visible y continuidad entre etapas

## Al recibir una idea

El flujo funcional es el primer producto de la skill. No esperes a que la persona pida un diagrama ni exijas un archivo Penpot para producirlo. Elige un identificador breve para el caso y conserva sus artefactos bajo `design/experience/<caso>/`; si el proyecto ya usa una carpeta de caso creada con esta skill, reutilízala.

Guarda `FLOW.md` con:

- objetivo, actores y alcance de la revisión;
- pantalla o estado inicial, pantallas/estados, acciones, condiciones, destinos y resultados;
- un diagrama `mermaid` de tipo `flowchart` que represente el recorrido y sus bifurcaciones;
- una tabla de transiciones con IDs semánticos estables, incluyendo condiciones y destinos todavía desconocidos;
- supuestos y preguntas pendientes, distinguiendo lo dicho por la persona de las inferencias del agente.

En la **misma respuesta** muestra el flujo en el chat. Usa un esquema de texto con flechas y ramas que se lea en una terminal sin soporte Mermaid; añade Mermaid si la interfaz lo representa. Incluye el enlace o la ruta de `FLOW.md`. El diagrama del chat y `FLOW.md` deben representar la misma revisión. Cuando el usuario corrija el flujo, actualiza ambos y muestra el cambio. Un bloque de código Mermaid sin vista legible en el chat no basta para una interfaz de terminal.

Ejemplo mínimo de vista de terminal:

```text
Inicio → Hoy
Hoy ── «Ver tareas» → Tareas
Tareas ├─ con tareas → Lista
       └─ sin tareas → Vacío ── «Añadir» → Nueva tarea
Nueva tarea ├─ guardar → Tareas
            └─ error → Formulario con error
```

El diagrama puede representarse después en Penpot si ayuda a la revisión, pero no depende de Penpot. El archivo de Penpot se solicita al comenzar la etapa visual posterior al flujo aceptado.

## Registrar la etapa sin inventar aprobaciones

Conserva `STATUS.md` junto a `FLOW.md`. Es un índice breve, no una fuente de aprobación por sí mismo. Registra la revisión del flujo, su estado (`propuesta` o `aceptada`), referencia a la aceptación explícita de la persona, etapa actual, artefactos existentes (`navigation.json`, vínculo Penpot, baseline) y pendientes. Registra el motivo de cada avance. Si una aceptación no puede vincularse a la revisión concreta que vio la persona, trátala como pendiente y pide revisión antes de proyectarla como aprobada. Una marca escrita por el agente no equivale a consentimiento humano.

Al iniciar otra sesión o recibir «continúa», lee `STATUS.md`, `FLOW.md` y los artefactos de la etapa; comprueba que existan y sean coherentes. Verifica el archivo Penpot por MCP en cada reanudación antes de escribir: una conexión anotada anteriormente puede haber caducado. Si se pide cambiar una etapa ya creada, actualiza la existente y las dependencias afectadas; no empieces de cero.

| Situación comprobada | Siguiente acción del agente |
| --- | --- |
| No hay flujo | Produce `FLOW.md` y muestra el recorrido en el chat. |
| Hay flujo propuesto, sin aceptación de esa revisión | Muestra o corrige el flujo y solicita su revisión; no inicia wireframe aprobado. |
| Flujo aceptado, sin wireframe | Comprueba MCP y archivo. Si no hay sesión, solicita crear/abrir y conectar el archivo. Cuando esté verificado, inicia el wireframe sin que el usuario tenga que nombrar la etapa. |
| Wireframe existente, navegación sin aceptar | Muestra la navegación y los pendientes; corrige el wireframe. |
| Wireframe aceptado, sin mockup | Propón y crea una pantalla visual representativa para revisión. |
| Mockup representativo aceptado, sin prototipo completo | Extiende el diseño y comprueba entrada y ruta principal del prototipo. |

Una instrucción como «crea la navegación» después de aceptar el flujo significa concretar la navegación en el wireframe. Antes de escribir en Penpot, ejecuta el preflight y verifica el `file_id`; si falta sesión, pide solo la acción manual de Penpot y retoma esta etapa al recibir «listo». No pidas que la persona repita el contexto ni que escriba `wireframe` en su prompt.
