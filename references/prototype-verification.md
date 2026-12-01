# Construcción y verificación del prototipo

## Contrato mínimo

Guarda junto al caso un `penpot-link.json` con `file_id`, páginas por ID y la entrada canónica **heredada de `navigation.json` del wireframe aceptado**. Ejemplo:

```json
{
  "prototype": {
    "entry_screen_id": "auth.login",
    "page_id": "<page-id>",
    "board_id": "<board-id>",
    "flow_name": "Entrada principal",
    "viewer_url": "<url verificada en View mode>",
    "status": "built-pending-review"
  }
}
```

`viewer_url` es una ayuda de revisión, no una identidad estable: los índices del visor pueden cambiar al reordenar boards. `file_id`, `page_id`, `board_id` y el ID semántico son la identidad. Para una sesión ya iniciada, registra otro flujo de escenario sin sustituir la entrada canónica.

## Orden de trabajo

1. Lee el archivo por MCP y comprueba `file_id`. Obtén los boards con sus IDs semánticos y los flows con su `startingBoard`.
2. Crea o comprueba el flow principal. Antes de dar por acabado el prototipo, abre View mode **desde la página de mockups** y verifica que la primera pantalla presentada sea `entry_screen_id`. Penpot puede abrir el primer board de la página aunque el flow principal empiece en otro. Reordena boards si es necesario, vuelve a abrir y comprueba; no concluyas nada solo por `page.flows`.
3. Para cada acción, localiza el control por `element_id` y anatomía del componente. Un título y un botón pueden tener el mismo texto. Comprueba que el destino sea un board existente y que el ID del board de origen no cambió. Evita interacciones duplicadas. Tras alterar una instancia de componente, vuelve a leer sus interacciones: una resincronización puede afectar sus descendientes.
4. Repite la [puerta de calidad de layout](layout-quality.md) para cada componente sustituido o copy cambiada. Exporta las pantallas representativas y comprueba cortes de texto, tarjetas y botones. La API de layout no sustituye la inspección visual.
5. Si el vínculo del proyecto contiene `primary_path`, ejecuta `python3 .opencode/skills/experience-design/scripts/prototype_check.py --config <ruta>/penpot-link.json`. Revisa sus errores de entrada, flow, board y destinos. Después abre View mode y pulsa controles reales de la ruta principal hasta su resultado. Prueba entradas secundarias para los escenarios representados. Si falta una transición del contrato, anótala como hueco del prototipo; no afirmes cobertura completa.
6. Recaptura la baseline y registra la prueba: fecha, archivo, página, entrada, ruta recorrida, resultado y límites. `built` indica que hay enlaces; `viewer-verified` indica clics observados; `accepted` solo tras revisión humana específica. Si no hay acceso al visor, deja `viewer-unverified` y un enlace claro para revisar.

Una pantalla abierta en la pestaña **Prototype** del editor no muestra todas las interacciones a la vez: se inspecciona el control seleccionado. La prueba de navegación se hace en **View mode**. Si la persona informa que “no navega”, primero reproduce el clic allí y verifica página, board, flow y control concretos; no supongas que está en la página equivocada ni le envíes una cadena de preguntas diagnósticas.
