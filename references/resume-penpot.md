# Retomar un diseño creado con experience-design

Este modo presupone que el diseño ya tiene IDs semánticos escritos por la skill y un contrato de experiencia guardado junto al proyecto. Si falta uno de ellos, primero reconstruye la correspondencia y marca cada vínculo como observado o inferido; no finjas continuidad.

## Entradas

- Contrato de experiencia versionado: pantallas, estados, acciones, condiciones, decisiones y preguntas pendientes.
- Vínculo Penpot: `file_id` y nombres/IDs de las páginas relevantes. Verifica el archivo conectado antes de operar.
- Captura anterior: estructura observada de boards, elementos, componentes, textos, tokens e interacciones, con digest.
- Revisión vigente y alcance solicitado por la persona. Una corrección de texto no exige rehacer todo el flujo.

El repositorio NextHarness conserva un ejemplo de agenda académica con contrato, `penpot-link.json`, `penpot-baseline.json` y una implementación Flutter. En una instalación independiente, los artefactos equivalentes se guardan en el proyecto de la persona.

## Captura y comparación

Con el plugin MCP conectado al archivo correcto:

```sh
python3 .opencode/skills/experience-design/scripts/penpot_reconcile.py capture \
  --config <ruta>/penpot-link.json --output <ruta>/penpot-current.json
python3 .opencode/skills/experience-design/scripts/penpot_reconcile.py compare \
  --before <ruta>/penpot-baseline.json --after <ruta>/penpot-current.json
```

El comando lee Penpot, no lo modifica. Un `file_id` distinto o una validación interna fallida detiene la captura. El resultado distingue pantallas, elementos, textos, componentes, interacciones, tokens, inicio del prototipo y sustituciones visuales que conservan ID semántico.

## Decidir qué hacer con un cambio

- **Visual:** actualiza la proyección o implementación afectada y conserva la intención funcional.
- **Contenido:** registra la nueva copia y revisa si implica una nueva regla.
- **Componente o tipo:** verifica su semántica. Si pierde vínculo de biblioteca, no conserves la clasificación solo por apariencia.
- **Interacción, inicio, pantalla o estado:** presenta el destino y las condiciones observadas frente al contrato anterior. Propón la modificación funcional y espera aceptación de esa revisión concreta antes de cambiar una decisión aprobada.
- **ID ausente, duplicado o shape reemplazado:** reconcilia identidad por evidencia; no enlazas silenciosamente por nombre o posición.

Tras la decisión, escribe una revisión nueva del contrato y la implementación afectada. Captura Penpot otra vez y verifica el recorrido; solo entonces actualiza la baseline. Las capturas y digests prueban qué se leyó, no aprobación humana. Si el archivo cambió durante el trabajo, vuelve a capturarlo antes de escribir o cerrar.

El script compara observaciones. Todavía no actualiza Flutter, no sincroniza Penpot en ambos sentidos y no sustituye el juicio sobre cambios funcionales.
