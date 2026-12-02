# Modelo operativo: de la idea al prototipo

**Estado:** diseño de integración para NextHarness. La conexión y una prueba vertical de agenda académica se completaron en Penpot; los supuestos de esa prueba no han sido aceptados como decisiones de producto. Los detalles históricos permanecen en el repositorio NextHarness.

## Decisión principal

NextHarness debe conservar un **modelo de experiencia** como fuente de significado; Penpot es una vista editable de ese modelo y una fuente de observaciones cuando la persona dibuja allí. El modelo contiene pantallas, estados, acciones, condiciones, destinos, elementos y decisiones. Un board o una conexión en Penpot aporta evidencia visual, pero no aprueba una regla de negocio.

```mermaid
flowchart LR
  I[Idea o producto existente] --> F[Flujo funcional revisable]
  F --> G[Modelo de experiencia versionado]
  G --> B[Boceto en Penpot]
  B --> W[Wireframe semántico]
  W --> M[Mockup con componentes y tokens]
  M --> P[Prototipo navegable]
  P --> H[Paquete para implementación]
  B & W & M & P --> R[Lectura MCP y comparación]
  R --> G
```

Para esta primera integración hay dos entradas operativas: idea nueva y reanudación de un archivo Penpot creado con esta skill. La segunda conserva contrato, IDs y baseline. Un diseño externo sin estos vínculos exige un proceso de adopción futuro; no se presenta como reanudación certificada. Si hay una UI en código o un producto legacy, el agente puede analizarlo, pero eso no queda cubierto por la prueba Penpot de este módulo.

**Responsabilidad de la conexión:** el agente trabaja el flujo y propone el nombre del archivo. Cuando se inicia la etapa visual, la persona crea y abre el archivo en Penpot Cloud, o abre el ya vinculado si reanuda, y pulsa `MCP → Connect` en esa pestaña. El agente verifica la sesión y el `file_id` mediante MCP antes de dibujar. No se exige automatización del navegador para esta integración.

## 1. Idea → flujo

**Entrada:** frase, conversación, brief, capturas, archivo de diseño o producto existente. El agente identifica actor, objetivo, punto de entrada, pasos, datos, salidas y casos de error. Para una idea como «al ingresar va a Home», propone al menos `Login`, acción `Ingresar`, destino `Home` y la pregunta de qué ocurre si falla el acceso; no inventa que ya existe autenticación.

**Vista para la persona:** el agente muestra por defecto un esquema de flechas y ramas en el chat/terminal, con condiciones y preguntas pendientes. Lo guarda simultáneamente en `design/experience/<caso>/FLOW.md`, con un diagrama Mermaid renderizable y una tabla técnica de transiciones. El usuario puede corregirlo en la conversación; cada revisión actualiza ambas vistas. No hace falta Penpot en esta etapa. Un mapa visual en Penpot es opcional si luego aporta valor.

**Salida para el agente:** grafo tipado con IDs estables: `screen`, `state`, `action`, `transition`, `guard`, `result`. Cada arista distingue `observed`, `inferred` y `confirmed`. El flujo puede mostrar una rama incompleta sin perderse en una imagen. El agente no pasa a crear pantallas como si el flujo estuviera aceptado hasta recibir una aceptación explícita de la revisión concreta.

La primera representación visual puede ser Mermaid generado desde el grafo. Un mapa en Penpot es opcional: resulta útil para editar espacialmente, pero sus flechas se importan como propuestas hasta reconciliarlas con el grafo. Esto evita exigir que el usuario sepa dibujar para empezar.

`STATUS.md` junto a `FLOW.md` indica la etapa alcanzada, la revisión y los artefactos que la respaldan. La aceptación del flujo se vincula a una respuesta explícita del usuario y a la revisión que vio; el archivo de estado por sí solo no constituye aprobación. Cuando el usuario pide continuar o crear la navegación, el agente consulta ese estado. Si el flujo aceptado aún no tiene wireframe, comprueba la sesión de Penpot y crea el wireframe al quedar conectada; no exige que el usuario conozca el nombre de la etapa. Véase [flujo y continuidad](references/flow-and-continuity.md).

## 2. Flujo → boceto

Si hace falta un boceto separado, se crea un board por pantalla o estado visual relevante, enlazado por `screen_id`. El agente coloca regiones aproximadas y componentes neutros de la Wireframe library. El usuario también puede arrastrar piezas y corregir la composición. Cuando el flujo ya es claro, se pasa directamente al wireframe.

El mapeo entre un componente Penpot y un tipo funcional pertenece a un **registro controlado por NextHarness**. Para cada pieza registra `library_id`, `component_id`, `kind`, anatomía permitida y versión del mapeo. La prueba local confirmó que una instancia conserva `component()` y que un rectángulo libre devuelve `null`. Un componente llamado `Buttons / Primary / Text` puede clasificarse como botón en ese registro; un rectángulo con la palabra «Ingresar» queda `unknown` hasta revisión.

El boceto conserva propósito y orden aproximado, sin pretender fijar tipografía, espaciado exacto o comportamiento responsive. Si falta una pieza en la biblioteca, se registra un hueco y se decide si usar un componente genérico marcado como tal o ampliar la biblioteca. No se debe crear una equivalencia silenciosa.

## 3. Boceto → wireframe

El agente relaciona cada región y control con el flujo. Un control accionable necesita `element_id`, `kind`, `label`, `action_id`, estado y referencia al shape de Penpot. Un contenedor registra jerarquía y distribución, pero no se vuelve accionable por apariencia. Para cada pantalla se especifican estados que importan (por ejemplo `ready`, `loading`, `error`, `empty`) y tamaños de pantalla pertinentes.

**La navegación se fija en esta etapa.** Un `navigation.json` guarda entrada principal, estados, controles, transiciones y condiciones. Se validan referencias y controles sin destino; se enlazan los controles en la página Penpot del wireframe y se prueba la ruta principal en View mode. La persona corrige y acepta la revisión del recorrido antes de pasar al mockup. Un boceto adicional es opcional. Véase [la guía y el ejemplo](references/wireframe-navigation.md).

El wireframe puede seguir usando la biblioteca neutra. Penpot aporta jerarquía, auto layout, dimensiones y componentes; el contrato aporta intención, reglas, datos y accesibilidad. El agente muestra una comparación entre ambos: acciones sin control, controles sin acción, pantallas sin entrada, destinos ausentes y estados no representados. La persona revisa solo esas diferencias y las pantallas afectadas.

Antes de multiplicar un componente neutro con texto, el agente ensaya una etiqueta larga y un ancho pertinente; la pieza debe distribuir el contenido mediante Flex o Grid y no recortarlo. Una biblioteca preexistente no queda exenta de esta comprobación. Véase [calidad de layout](references/layout-quality.md).

## 4. Wireframe → mockup

Se elige primero una pantalla representativa. El agente busca sistema visual existente del proyecto; si no existe, propone una dirección y un conjunto pequeño de tokens. Aplica componentes visuales compatibles a esa pantalla para que el usuario pueda evaluar apariencia, densidad, jerarquía y legibilidad antes de expandirla.

La transformación se hace mediante un mapeo explícito `wireframe_element_id → visual_component_id`. Conserva `screen_id`, `element_id`, `action_id` y los vínculos funcionales aunque cambie el shape de Penpot. Si se sustituye una instancia y Penpot asigna otro `shape_id`, el nuevo ID queda como referencia visual de la misma entidad de NextHarness. Esa sustitución aún no se ha probado; no debe declararse automática hasta verificar metadatos, IDs y diff en un archivo real.

La entrada, los destinos y las condiciones se copian de la revisión aceptada de `navigation.json`. Si el mockup requiere un cambio funcional, se vuelve a revisar ese contrato antes de actualizar sus enlaces.

El mockup añade tokens, variantes, iconos, imágenes y contenido final o marcado como provisional. Cada valor visual puede venir de un sistema existente, una decisión del usuario o una propuesta del agente. El paquete de diseño de `packs/design/` es el lugar para validar tokens y componentes; no redefine el flujo.

La sustitución visual puede romper el layout aunque conserve IDs y destinos. Antes de propagar un componente, se revisan Flex/Grid, sizing, padding y texto largo en la pantalla representativa. Después se exportan las pantallas afectadas y se comprueba que no haya recortes ni superposiciones. La revisión se repite cuando cambia la copia o el componente.

## 5. Mockup → prototipo

Las conexiones de Penpot representan navegación y overlays visibles definidos desde el wireframe. El agente puede crear y leer un `click → navigate-to`: esto ya se probó con `Login → Home`. Para una transición con condición, el contrato conserva la condición y Penpot muestra los destinos o estados necesarios. Si Penpot no puede simular la validación, el prototipo se etiqueta como **simulado**; si se necesita probar entrada, datos o permisos reales, se construye además un prototipo en código.

El contrato conserva una entrada canónica (`entry_screen_id`, `page_id`, `board_id`, `flow_name`). El orden de boards del visor puede hacer que **View mode** abra otra pantalla aunque el flow apunte a la correcta. Por eso se prueba el inicio real del visor y se registra un enlace directo revisado. Las rutas principales se prueban con clics en el visor; contar interacciones por MCP solo verifica estructura. Los flujos para errores y estados vacíos son entradas de escenario, no reemplazan la entrada principal. Sigue [la guía de verificación](references/prototype-verification.md).

La revisión recorre tareas concretas, no solo pantallas aisladas: entrada, acción, espera, éxito, fallo y retorno cuando correspondan. El agente compara `screen_id`, `action_id`, destino, contenido esencial y estado entre flujo, wireframe y mockup. Un enlace visual cambiado por el usuario genera un diff; no cambia automáticamente la regla de negocio aprobada.

## 6. Prototipo → implementación

La salida es un paquete trazable: grafo funcional, árbol semántico por pantalla, diseño Penpot con revisión, tokens, componentes, recursos y decisiones abiertas. El implementador mapea cada elemento a la tecnología elegida. Penpot no es un generador universal de código: medidas y estilos ayudan, pero estado, accesibilidad, responsive, validaciones y APIs deben implementarse y verificarse en el destino.

## Identidad, evidencia y revisión

Un registro mínimo de transición y control tendría esta forma conceptual:

```json
{
  "screen_id": "auth.login",
  "element_id": "auth.login.submit",
  "kind": "button",
  "action_id": "auth.submit",
  "transition": {
    "trigger": "activate",
    "guard": "credentials.valid",
    "destination": "home.ready",
    "guard_status": "proposed"
  },
  "visual_ref": {
    "provider": "penpot",
    "file_id": "...",
    "page_id": "...",
    "shape_id": "...",
    "component_id": "..."
  },
  "evidence": "component-instance-and-prototype-link"
}
```

Es un ejemplo, **no un schema implementado**. El contrato real debe validar unicidad, referencias, estados, condiciones, procedencia, revisión y digest. Una aceptación humana debe vincular actor, canal, alcance y digest de la revisión; una marca `approved` escrita por el agente no basta. Engram puede recordar el razonamiento de la conversación; el contrato y el recibo mantienen la autoridad verificable.

## Cambios hechos directamente en Penpot

1. Leer solo las páginas o boards afectados mediante MCP y su revisión actual.
2. Comparar contra la última proyección registrada por NextHarness, usando IDs estables y referencias de shapes.
3. Clasificar cambios como visuales, estructurales, funcionales aparentes o desconocidos. Un componente separado de su biblioteca pierde la clasificación confirmada por componente.
4. Mostrar a la persona el diff de intención: «se movió el botón», «se cambió el destino», «se añadió una figura sin tipo».
5. Incorporar cambios visuales observados; proponer cambios funcionales para aceptación. Conservar la decisión previa hasta entonces.

Si falta el plugin, el archivo está cerrado o MCP falla, el agente puede seguir conversando sobre el flujo y el contrato, pero no declara sincronizado el diseño. Si el archivo cambia durante una lectura o escritura, debe volver a leer antes de presentar el resultado. La sincronización bidireccional simultánea queda fuera de la primera versión.

La [guía de reanudación](references/resume-penpot.md) y `scripts/penpot_reconcile.py` capturan el archivo conectado y comparan su estructura con una baseline por IDs semánticos. En la prueba de agenda, un texto cambiado produjo `content` y `review-required`; al restaurarlo volvió a `unchanged`. Una modificación de navegación inferior a selector en encabezado produjo un diff y se trasladó a Flutter. El comparador no actualiza la implementación automáticamente.

## Uso de contexto y tokens del agente

El agente no necesita cargar el archivo completo ni enviar capturas de todas las pantallas en cada vuelta. Primero consulta el índice de páginas, componentes y conexiones; después lee los shapes y exporta vistas solo de la tarea activa. Conserva un resumen estructurado con IDs, revisión y digest. Relee cuando cambia la fuente o el usuario corrige algo. Genera una pantalla representativa antes de propagar el estilo. Las capturas se usan para revisión visual, mientras que las decisiones funcionales se mantienen en el contrato.

## Qué está probado y qué demuestra la próxima prueba

| Eslabón | Estado actual | Prueba necesaria |
|---|---|---|
| MCP ↔ archivo Penpot | Probado localmente | Repetir tras reinicio del entorno. |
| Componente reconocible y figura libre | Probado en kit importado | Ampliar el registro a controles y contenedores necesarios. |
| Interacción visual `click → board` | Probada | Bifurcaciones, overlays y cambio manual de destino. |
| Idea → flujo revisado | Reserva de salas F3 aceptada con recibo y digest | Repetir con otro caso y comprobar recuperación entre sesiones. |
| Flujo → boceto → wireframe | Probado manualmente con la agenda académica | Automatizar la proyección; añadir errores y variantes de tamaño. |
| Wireframe → mockup | Probado manualmente con cuatro estados y siete acciones | Probar sustitución de componentes y cambios del usuario conservando IDs. |
| Prototipo → código | Demo Flutter 3.50.1 realizada para la agenda; test de widgets, análisis y build web aprobados | Probar en Android/iOS y repetir el traspaso con otro diseño. |
| Penpot propio → cambio → Flutter | Captura, diff de 119 cambios, selector superior en Penpot y actualización selectiva de Flutter probados | Probar un destino o condición alterados y sustitución de componentes con identidad preservada. |

La agenda académica proporcionó mapa, wireframes, mockups, navegación real, comparación estructural, demo Flutter y un cambio de navegación trasladado entre Penpot y Flutter. Aún faltan un flujo corregido y aceptado por la persona, cambios de destino/condición reconciliados, adopción de archivos externos y generación reutilizable del pipeline. Hasta entonces, **no se debe presentar la fase completa como producto funcional**.
