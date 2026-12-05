# Datos de muestra para la demostración

Datos **ficticios** para el guion de demostración (`KIT-VENTAS.md` §3). Ninguna fila corresponde a una empresa, persona o contacto real: los dominios terminan en `.example` (reservado, no existe) y los teléfonos son de relleno. No los reemplaces por datos reales de clientes.

| Archivo | Se importa en | Errores incluidos a propósito |
|---|---|---|
| `demo-clientes.csv` | Panel → Clientes → Importar CSV | correo repetido con otro formato (mayúsculas y espacios), nombre repetido, cliente sin correo ni teléfono |
| `demo-productos.csv` | Panel → Productos → Importar CSV | precio 0, producto sin precio, precios en formato colombiano (`$ 18.500`, `45.500`) |
| `demo-productos-sku-repetido.csv` | Panel → Productos → Importar CSV | SKU repetido en el mismo archivo: el panel **rechaza todo el archivo** e indica la fila. Úsalo para mostrar que una carga con errores no ensucia la base |
| `demo-bodegas.csv` | Panel → Bodegas → Importar CSV | bodega sin ubicación |
| `demo-existencias.csv` | Panel → Inventario → Importar existencias desde CSV (después de productos y bodegas) | existencias en formato colombiano (`1.250`); tres existencias en su mínimo o por debajo, una de ellas agotada, para la pregunta «¿Qué productos tienen stock bajo?» del Asistente |

Formato: separador `;` y BOM UTF-8, como el que exporta el panel, para que Excel en español los abra con tildes y columnas.

**Uso en la demo.** Importa productos, bodegas y clientes, y después las existencias, en una cuenta de prueba (nunca en la de un cliente) y muestra cómo quedan clientes, productos y bodegas en un solo lugar. Si la rama del 26-11 (`claude/laughing-curie-700g4h`, «Revisa la calidad de mis datos») ya está fusionada, escribe esa frase en el Asistente: debe señalar el cliente sin contacto, el correo repetido, el nombre repetido y los productos con precio 0 o sin precio. Sin esa rama, el asistente no hace esa revisión.

Al terminar, borra la cuenta o los registros de prueba.
