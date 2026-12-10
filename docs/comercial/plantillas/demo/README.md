# Datos de muestra para la demostración

Datos **ficticios** para el guion de demostración (`KIT-VENTAS.md` §3). Ninguna fila corresponde a una empresa, persona o contacto real: los dominios terminan en `.example` (reservado, no existe) y los teléfonos son de relleno. No los reemplaces por datos reales de clientes.

| Archivo | Se importa en | Errores incluidos a propósito |
|---|---|---|
| `demo-clientes.csv` | Panel → Clientes → Importar CSV | correo repetido con otro formato (mayúsculas y espacios), nombre repetido, cliente sin correo ni teléfono |
| `demo-productos.csv` | Panel → Productos → Importar CSV | precio 0, producto sin precio, precios en formato colombiano (`$ 18.500`, `45.500`), el mismo tornillo con dos SKU (`TOR-001` y `TOR-002`) |
| `demo-productos-sku-repetido.csv` | Panel → Productos → Importar CSV | SKU repetido en el mismo archivo: el panel **rechaza todo el archivo** e indica la fila. Úsalo para mostrar que una carga con errores no ensucia la base |
| `demo-bodegas.csv` | Panel → Bodegas → Importar CSV | bodega sin ubicación |
| `demo-existencias.csv` | Panel → Inventario → Importar existencias desde CSV (después de productos y bodegas) | cantidad en formato colombiano (`1.250`); tres existencias en su mínimo o por debajo, una de ellas agotada, para la pregunta «¿Qué productos debo reponer?» del Asistente |

Formato: separador `;` y BOM UTF-8, como el que exporta el panel, para que Excel en español los abra con tildes y columnas.

**Uso en la demo.** Importa clientes, productos y bodegas, y después las existencias, en una cuenta de prueba (nunca en la de un cliente) y muestra cómo quedan clientes, productos y bodegas en un solo lugar. Después escribe «Revisa la calidad de mis datos» en el Asistente: debe señalar el cliente sin contacto, el correo repetido, el nombre repetido, los productos con precio 0 o sin precio y el tornillo registrado con dos SKU (`TOR-001` y `TOR-002`). Luego pregunta «¿Qué productos debo reponer?»: debe listar primero la pintura agotada en Punto de venta Centro, y después el tornillo (40 de 50) y el taladro (3 de 3).

Al terminar, borra la cuenta o los registros de prueba.
