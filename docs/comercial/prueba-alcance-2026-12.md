# Prueba de alcance con prospectos — diciembre 2026

**Estado:** lista para enviar. Contacto autorizado el 02-12-2026. No se ha enviado ningún mensaje.

**Objetivo:** medir el interés real por EDITH con un grupo pequeño de prospectos antes de invertir más en marketing. Sirve como referencia del alcance que tiene hoy el proyecto.

## 1. Qué se mide

| Métrica | Cómo se cuenta | Meta de referencia |
|---|---|---|
| Mensajes enviados | Uno por prospecto, por un solo canal | 15 en 5 días hábiles |
| Respuestas | Cualquier respuesta, aunque sea un «no» | 5 (≈ 33 %) |
| Conversaciones de descubrimiento | Llamada de 20 min (`KIT-VENTAS.md` §2) | 3 |
| Demos | Demo con los CSV ficticios (`KIT-VENTAS.md` §3) | 2 |
| Propuestas de Piloto | Piloto 30 días, COP 1.200.000 | 1 |

Las metas son una referencia para la primera ronda, no un dato del mercado. Registra cada prospecto en `plantillas/registro-oportunidades.xlsx`, con el estado `contactado` el día del envío. Una respuesta no es una venta: el estado `cliente` solo se usa cuando hay un pago recibido.

## 2. A quién escribir (15 prospectos)

Para cada uno debe haber una persona concreta que **tú conozcas** o que se pueda verificar en una fuente pública (LinkedIn, la web de la empresa o la Cámara de Comercio). No se inventan nombres ni correos.

| Grupo | Cuántos | Perfil | Por qué |
|---|---|---|---|
| Ferreterías medianas | 6 | De 500 a 2.000 referencias, una o varias bodegas, con Siigo o Alegra | Segmento del ICP. Muestra la nueva respuesta de stock bajo |
| Distribuidoras o comercializadoras | 5 | De 11 a 50 empleados; clientes y productos repartidos en varios Excel | Problema de datos duplicados antes del cierre |
| Contadores | 4 | Atienden a varias pymes de comercio | Canal de referidos del 20 % (`KIT-VENTAS.md` §1) |

Empieza por tu red personal, que es donde la tasa de respuesta es mayor, y completa con LinkedIn.

## 3. Mensajes

Cambia los `[corchetes]` antes de enviar. No prometas integraciones con Siigo ni Alegra: solo se cargan los archivos Excel o CSV que esos programas exportan.

### Ferretería (WhatsApp o LinkedIn)

> Hola [nombre]. Estoy lanzando EDITH, una herramienta para ferreterías que ya trabajan con [Siigo/Alegra] pero llevan el inventario en Excel. Cargamos tus archivos y puedes preguntar en español, por ejemplo «¿qué productos tienen stock bajo?», y te responde bodega por bodega qué está agotado o por debajo del mínimo. También te muestra los productos duplicados o sin precio antes del cierre de diciembre. Busco pocas empresas para un piloto con acompañamiento. ¿Te muestro en 20 minutos con datos de prueba?

### Distribuidora o comercializadora

> Hola [nombre]. En [empresa], ¿los clientes y productos están en un solo sistema o en varios Excel? Estoy lanzando EDITH: cargamos esos archivos, te mostramos los clientes repetidos, los que no tienen datos de contacto y los productos sin precio, y luego puedes consultarlo todo en un solo lugar. No reemplaza tu software contable. ¿Te interesa verlo en 20 minutos con datos de prueba?

### Contador

Usa el mensaje aprobado de `KIT-VENTAS.md` §1 («Contadores y consultores») sin cambios. Incluye la comisión del 20 %.

### Seguimiento (solo una vez, a los 3 días hábiles, si no responde)

> Hola [nombre], te escribo de nuevo por si se perdió el mensaje. Si no es buen momento por el cierre de año, dime y te escribo en enero.

Si sigue sin responder, marca la oportunidad como `perdido` con el motivo «Sin respuesta». No insistas más.

## 4. Material de referencia para la conversación

- **Demo en vivo:** `www.edith-intelligence.com`, con la cuenta de demostración (`python scripts/seed_demo.py`) y los CSV ficticios de `plantillas/demo`. No uses datos reales de ningún prospecto sin su autorización por escrito (Ley 1581 de 2012).
- **Frases que sí se pueden decir:** «carga tus Excel», «revisión de calidad de datos», «stock bajo por bodega», «tus datos solo los ve tu empresa».
- **Frases que no:** integración automática con Siigo o Alegra; «inteligencia artificial generativa» (el asistente responde consultas predefinidas, `KIT-VENTAS.md` §3); clientes actuales (hoy no hay ninguno); cifras de ventas perdidas por agotados (no hay una fuente fiable).

## 5. Revisión al cierre de la prueba

A los 5 días hábiles del primer envío, anota en la bitácora del día:

- los mensajes enviados y las respuestas;
- las objeciones que se repitieron;
- qué segmento respondió mejor.

Con eso se decide si conviene seguir con ferreterías o cambiar de segmento.
