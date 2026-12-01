# Navegación definida en el wireframe

El flujo funcional fija intención y condiciones. El wireframe convierte esa intención en **pantallas, estados y controles concretos**, con una entrada principal y destinos. El boceto previo es opcional: si la persona ya explicó suficientemente la idea, se puede pasar directamente al wireframe.

## Artefacto obligatorio

Guarda `navigation.json` junto al caso. Usa como punto de partida [este ejemplo](navigation.example.json). El archivo contiene:

- `entry`: primer estado que debe ver alguien sin contexto previo. Si hay una sesión ya abierta, represéntala como `scenario_entry`, sin reemplazar la entrada principal.
- `states`: cada pantalla y estado visible (`ready`, `empty`, `error`, etc.). Marca resultados finales con `terminal`; para estados que solo se inspeccionan como escenario, usa `scenario_entry`.
- `controls`: cada botón, enlace, tarjeta o gesto accionable del wireframe con ID estable, ubicación, tipo, etiqueta y `action_id`. Un elemento decorativo no se registra como control. Un control todavía indefinido lleva `deferred_reason` visible; no se simula como funcional.
- `transitions`: cada salida con `control_id`, destino y condición. Dos resultados del mismo control pueden compartir origen y diferir por `guard`. Si Penpot no evalúa la condición, el enlace visual representa una rama de muestra y los demás estados se revisan con entradas de escenario; el contrato sigue conservando todas las ramas.

Ejecuta `python3 .opencode/skills/experience-design/scripts/wireframe_navigation.py <ruta>/navigation.json`. El script comprueba identidad, referencias, destinos, estados sin salida y controles sin transición. Esta prueba es estructural; la aceptación del recorrido corresponde a la persona.

## En Penpot

1. Crea un board por estado que tenga apariencia distinta y conserva su ID semántico. Registra `page_id` y `board_id` en el vínculo del caso.
2. Usa componentes neutros y vincula cada control a su `action_id`. Identifícalo por componente y shape, no por la primera coincidencia de texto. Antes de reutilizar piezas con texto, aplica la [puerta de autolayout y recortes](layout-quality.md).
3. Conecta las pantallas en la **página del wireframe**. Fija el flow principal en `entry` y entradas secundarias en estados de error o vacío. Comprueba que el visor abra en la entrada y recorre la ruta principal con clics.
4. Muestra al usuario el wireframe navegable y un resumen breve: inicio, pasos principales, bifurcaciones, retornos y controles aplazados. Incorpora sus correcciones en `navigation.json` y en Penpot. Registra la revisión aceptada. Si no se puede comprobar el visor, marca `viewer-unverified` y no digas que la navegación está probada.

## Traspaso al mockup

El mockup consume la revisión aceptada de `navigation.json`. Conserva `entry`, IDs de estado/control/acción y destinos. Cambia presentación, componentes visuales y contenido. Si un cambio visual mueve un botón o sustituye su shape, conserva su ID semántico y vuelve a comprobar el enlace **y el layout con texto variable**. Una modificación de destino o condición abre una revisión del wireframe antes de propagarse. El prototipo final añade fidelidad y pruebas, pero no descubre por primera vez qué pantalla sigue a cada acción.
