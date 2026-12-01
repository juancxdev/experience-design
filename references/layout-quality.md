# Autolayout y revisión de recortes

Esta comprobación se aplica **desde el wireframe** y se repite al sustituir piezas para el mockup. El problema que motivó la regla fue concreto: botones y tarjetas con texto visible parcialmente porque el contenedor conservaba dimensiones fijas al cambiar la copia.

## Construir componentes que admitan contenido variable

- Para botones, chips, campos, tarjetas, filas, avisos y diálogos reutilizables que contienen texto, usa un board con **Flex Layout o Grid Layout**. Define dirección, alineación, padding y gap según su anatomía. Penpot permite añadir Flex Layout con `board.addFlexLayout()`; comprueba después `board.flex` o `board.grid` en el componente principal y en la instancia usada.
- Decide el tamaño de cada eje por su función: `auto/fit` cuando debe crecer con el contenido, `fill` cuando debe ocupar el espacio disponible, y tamaño fijo solo cuando es una restricción deliberada. El texto debe poder ajustarse o crecer según el control; un texto posicionado de forma absoluta dentro de una pieza reutilizable necesita justificación y prueba visual.
- No supongas que una biblioteca existente es apta por su nombre. Antes de multiplicar una instancia, reemplaza su etiqueta con el texto más largo previsto y comprueba si crece o se ajusta. Si falla, adapta el componente o usa otro; no propagues una pieza defectuosa.
- Las pantallas completas pueden tener un tamaño fijo de dispositivo; esta regla se centra en **regiones y componentes que alojan contenido variable**. Iconos y adornos sin texto pueden conservar geometría fija.

## Puerta antes del mockup y del prototipo

1. Ensaya una pantalla representativa y al menos una pantalla con contenido largo. Usa etiquetas cortas y largas, y una tarjeta o estado con dos líneas. Comprueba el ancho objetivo y uno más estrecho que sea pertinente para el proyecto.
2. Lee por MCP los componentes y textos afectados. Para cada componente con texto, registra si su board principal tiene `flex` o `grid`, y revisa las propiedades de tamaño. `textBounds` del shape de texto indica la caja que cubre el texto incluso si desborda su caja de selección; úsalo para detectar **candidatos** a recorte, especialmente cuando un ancestro tiene `clipContent`. Un resultado numérico no reemplaza la inspección visual.
3. Exporta o abre en View mode las pantallas ensayadas. Verifica que no haya texto cortado, controles superpuestos, padding perdido ni acciones fuera del área visible. Vuelve a revisar tras cambiar copy, tamaño, tipografía o componente.
4. Conserva un registro por pantalla: ancho, textos ensayados, componentes, hallazgos, corrección y resultado visual. Si falta una prueba o queda un recorte, no declares el wireframe/mockup listo para la siguiente etapa. Presenta el hallazgo concreto en vez de pedir al usuario que diagnostique el layout.

La [documentación de Penpot sobre Flexible Layouts](https://help.penpot.app/user-guide/designing/flexible-layouts/) explica `fit`, `fill`, padding y ejemplos de botones y listas. La [documentación de texto](https://help.penpot.app/user-guide/designing/text-typo/) distingue caja automática, altura automática y tamaño fijo. El plugin expone `board.flex`, `board.grid`, `board.clipContent` y `text.textBounds` para apoyar la inspección estructural.
