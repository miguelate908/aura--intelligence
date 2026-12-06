# EDITH Intelligence — Plan de comercialización (90 días)

Fecha: 16 de noviembre de 2026 · Supuesto de mercado: Colombia, precios en COP (referencia ≈ 4.000 COP/USD). Si vendes en otro país, ajusta la moneda y el apartado legal; la lógica no cambia.

---

La [estrategia corporativa y hoja de ruta](../ESTRATEGIA-EDITH.md) organiza esta oferta por línea de negocio. Las condiciones económicas se consultan en las secciones 4 y 6 de este plan.

## 1. Diagnóstico honesto: qué se puede vender hoy

| Capacidad | Estado real | ¿Vendible? |
|---|---|---|
| Registro centralizado de clientes, productos y bodegas por empresa (multiempresa, aislamiento por token) | Operativo | Sí, como base |
| Eventos automáticos (historial de altas) | Operativo | Sí, como trazabilidad básica |
| Grafo de relaciones empresa → clientes / productos / bodegas | Operativo | Sí, es el diferenciador visual en la demo |
| Asistente de consultas por reglas (resúmenes, conteos, filtros de precio, búsqueda) | Operativo | Sí, presentándolo como "consultas en lenguaje sencillo", **no** como IA |
| Importación CSV de clientes, productos y bodegas (exportar primero las hojas de Excel a CSV) | Implementada | Imprescindible para pilotos |
| Datos de demostración para ventas | Archivos sintéticos en `plantillas/demo/` | Imprescindible para demos |
| Existencias y mínimos por producto y bodega | Implementados en el panel y la API | Demostración con datos sintéticos. Validar concurrencia antes de comprometer una operación real |
| Pedidos y ventas | Sin módulo verificado | Fuera de la oferta |
| Varios usuarios por empresa | No existe (1 usuario administrador) | No prometer; vender por empresa |
| Integraciones (ERP, Siigo, Alegra, Shopify) | No existe | No prometer |
| IA generativa, oportunidades y riesgos | Propuesta | Solo como hoja de ruta |
| Cobro automático / suscripciones en la plataforma | No existe | No hace falta en los primeros 10 clientes |

**Conclusión.** EDITH aún no es un SaaS de autoservicio: nadie va a registrarse solo, cargar datos a mano y pagar con tarjeta. Sí es suficiente para una **oferta híbrida servicio + software**: tú cargas y organizas los datos del cliente, EDITH es la herramienta donde los ve, y cobras por el resultado (orden y visibilidad), no por las funciones. Los ingresos de servicio financian el producto, y cada piloto te dice qué construir a continuación.

**Regla operativa desde hoy:** no se construye ninguna funcionalidad nueva que no haya sido pedida por un cliente que pagó o que firmó un piloto.

---

## 2. Cliente ideal (ICP)

**Primario:** pymes de distribución, comercio mayorista/minorista y manufactura liviana, de 11 a 200 empleados, que llevan clientes, productos y bodegas en hojas de Excel separadas o en un software contable que no les da visión operativa.

- **Quién decide:** gerente general o dueño; **quién usa:** gerente de operaciones, logística o comercial.
- **Señales de dolor:** "tenemos todo en Excel", "cada bodega lleva su archivo", "no sé qué clientes compran qué", "dependo de una persona para saber dónde está la información".
- **Por qué te compran a ti y no a un ERP:** un ERP cuesta decenas de millones y meses de implantación; EDITH les da orden en semanas, con acompañamiento personal y a precio de pyme.
- **Lo que ya usan:** la mayoría lleva la contabilidad y la facturación electrónica en Siigo o Alegra. EDITH no compite con ese software: lo complementa (ver §3.1).

**Secundario (oportunista):** consultores y contadores que atienden varias pymes y podrían revender o recomendar EDITH (canal de referidos, sección 6).

**Evitar por ahora:** empresas grandes (piden certificaciones, SSO, contratos de seguridad), startups sin datos y clientes que piden IA como requisito principal.

---

## 3. Propuesta de valor

> **"Tus clientes, productos y bodegas en un solo lugar, organizados y conectados en 30 días — sin cambiar de sistema y sin que tu equipo tenga que digitar nada."**

Mensajes de apoyo (todos verdaderos hoy):
1. Cargamos tus archivos de Excel por ti.
2. Ves cómo se relacionan clientes, productos y bodegas en un mapa visual.
3. Haces preguntas sencillas ("¿cuántos clientes tengo?", "productos de más de 100.000") y obtienes respuesta inmediata.
4. Tus datos están separados de los de otras empresas y protegidos con acceso por contraseña.

### 3.1 Posicionamiento frente a Siigo y Alegra

> **"Siigo o Alegra llevan tu contabilidad. EDITH ordena y conecta lo que hoy vive en Excel: tus clientes, tus productos y tus bodegas."**

- **No es un software contable ni lo reemplaza.** No factura, no lleva contabilidad, no liquida nómina ni declara impuestos. El cliente sigue usando su Siigo o Alegra como hoy.
- **Qué aporta encima:** un solo lugar para la información operativa que el software contable no ordena por ellos (archivos de Excel por bodega, listas de clientes y productos duplicadas) y el servicio de cargarla, depurarla y mostrar cómo se relaciona.
- **Se vende como servicio + software, no como "otro programa".** El Piloto es la entrada; el plan mensual paga que los datos sigan ordenados.
- **Lo que no se dice:** que EDITH se integra con Siigo o Alegra (no existe; §1). Sí se puede decir: *"si tu software te deja exportar a Excel o CSV, cargamos ese archivo"*. Confírmalo con un archivo real del prospecto antes de prometerlo.
- **Cuándo no somos la respuesta:** si el prospecto ya usa de verdad los módulos de inventario de su software contable y tiene clientes y productos ordenados ahí, EDITH aporta poco. Agradece y descalifica.

---

## 4. Oferta y precios

Se vende **por empresa**, no por usuario (aún no hay multiusuario).

| Oferta | Precio | Incluye | Objetivo |
|---|---|---|---|
| **Piloto EDITH 30 días** | **COP 1.200.000** pago único (≈ USD 300) | Carga inicial desde Excel/CSV (hasta 5.000 registros), configuración de la cuenta, 2 sesiones de trabajo, informe de hallazgos sobre la calidad y organización de los datos | Puerta de entrada. 100 % acreditable al plan anual si contratan en los 15 días siguientes |
| **Plan Esencial** | **COP 290.000 / mes** | Cuenta de empresa, hasta 10.000 registros, una recarga mensual asistida, soporte por correo en 2 días hábiles | Pymes pequeñas |
| **Plan Profesional** | **COP 690.000 / mes** | Hasta 50.000 registros, recargas asistidas ilimitadas, reunión mensual de revisión con informe, soporte por WhatsApp en 1 día hábil, prioridad en la hoja de ruta | Cliente objetivo |
| **Desarrollo a medida** | Desde COP 3.500.000 (cotización) | Módulo o integración que el cliente necesite (p. ej. importación desde su software) | Financia producto; lo desarrollado entra al producto general |

- **Pago anual:** 2 meses gratis (10 × mensualidad). Prioriza vender anual: mejora tu caja.
- **Descuento de fundador:** los 5 primeros clientes conservan su precio de por vida a cambio de un testimonio y permiso para usar su logo. No des otros descuentos.
- **Por qué estos precios:** el piloto cubre ~12–15 horas de tu trabajo; el Plan Profesional equivale a menos que medio salario mínimo y reemplaza horas de un auxiliar consolidando archivos. Sube precios después del cliente 10.

### 4.1 Referencia de mercado y decisión sobre el Plan Esencial

> **Decisión (25-11-2026): opción A aprobada.** El Plan Esencial se mantiene en COP 290.000/mes; los precios de la tabla anterior no cambian.

**Precios públicos de referencia (consultados el 25-11-2026; fuentes de terceros, no verificadas con los proveedores):**

| Software | Plan | Precio publicado | Fuente |
|---|---|---|---|
| Siigo | Siigo Nube Profesional | COP 145.993/mes con pago anual (COP 1.751.920/año) | guiadesoftware.com, actualizado 11-11-2026 |
| Siigo | Siigo Nube Emprendedor (3 usuarios) | COP 191.327/mes | guiadesoftware.com (11-11-2026) y blog.alegra.com (16-07-2026) |
| Siigo | Siigo Nube Emprendedor, precio de lista | COP 2.869.900/año (≈ 239.000/mes) | guiadesoftware.com (11-11-2026) |
| Alegra | Emprendedor (1 usuario, ingresos hasta COP 10 M/mes) | COP 74.900/mes; COP 56.175/mes con pago anual | blog.alegra.com (16-07-2026); guiadesoftware.com (11-11-2026) |
| Alegra | Pyme (2 usuarios, 2 bodegas, ingresos hasta COP 40 M/mes) | COP 163.900/mes; COP 122.925/mes con pago anual | ídem |
| Alegra | Pro (3 usuarios, 10 bodegas, ingresos hasta COP 180 M/mes) | COP 250.900/mes; COP 188.175/mes con pago anual | ídem |
| Alegra | Plus (8 usuarios, 100 bodegas) | COP 319.900/mes | blog.alegra.com (16-07-2026) |

Ninguna fuente indica si los precios incluyen IVA. Las páginas oficiales de precios de Siigo consultadas (`siigo.com/planes/`, `/precios/`, `/planes-precios/`) respondieron 404 el 25-11-2026, y las de Alegra (`alegra.com/colombia/precios/`, `/contabilidad/precios/`) cargaron sin mostrar planes. El rango "COP 89.000–191.000" de la investigación anterior se queda corto por abajo: el plan de entrada de Alegra aparece en COP 74.900 (o menos con pago anual), y sus planes superiores (Pro y Plus) cuestan lo mismo o más que el Esencial. El blog de Alegra es de un competidor de Siigo; la guía declara enlaces de afiliado y advierte que los descuentos de Siigo aplican solo a clientes nuevos. Antes de citar una cifra a un prospecto, revísala en la web del proveedor ese mismo día.

**Lectura:** el Plan Esencial (COP 290.000) cuesta más que los planes pyme de entrada de Siigo y Alegra, que son los que usa el ICP. Además, esos planes ya incluyen manejo de bodegas o inventario (Alegra Pyme: 2 bodegas; Siigo Nube Emprendedor: contabilidad e inventario, según el blog de Alegra). Quien compare "programa contra programa" verá a EDITH como caro. La comparación correcta es contra el tiempo de un auxiliar consolidando Excel y contra un servicio de depuración de datos, porque el Esencial incluye trabajo tuyo (una recarga asistida al mes) que el software contable no incluye.

**Opciones evaluadas:**

| Opción | A favor | En contra |
|---|---|---|
| **A. Mantener COP 290.000 y reempaquetar el mensaje** | No hay datos de ventas que pidan bajar: el repositorio no registra demos, pilotos ni clientes todavía. Protege el margen de un negocio de una sola persona. Mantiene la proyección del §9 (promedio COP 490.000). | Algunos prospectos se irán por precio sin escuchar el argumento. |
| **B. Bajar el Esencial (p. ej. a ≈ COP 190.000)** | Quita la objeción de entrada. | Te ubica como "otro software contable" y compites por precio con empresas grandes. Los 5 clientes fundadores conservan su precio de por vida (§4): bajar antes de vender fija para siempre el precio más bajo. Necesitarías más clientes para el mismo MRR, con el mismo tiempo tuyo de soporte. |
| **C. Añadir un plan inferior sin servicio** (autoservicio con importación CSV, sin recarga asistida) | Da una puerta barata si la objeción se confirma. | Más planes que explicar y más soporte sin cobro; sin varios usuarios ni límites por plan en el código, aún no es un producto de autoservicio (§1). |

**Opción aprobada: A, con una regla para revisar.**

1. **Mantener el precio de lista** del Plan Esencial en COP 290.000 y no ofrecerlo como primera opción: vender primero el **Piloto** y, al cierre, el **Profesional**; el Esencial queda como alternativa si el presupuesto no alcanza.
2. **Reempaquetar cómo se presenta** (texto, no precio): describirlo como *"servicio mensual de datos ordenados: tu información operativa actualizada cada mes por nosotros, como complemento de tu Siigo o Alegra"*, y siempre junto al cálculo de horas ahorradas (objeción en `KIT-VENTAS.md` §5).
3. **Regla de revisión:** registra en el CRM el motivo de cada oportunidad perdida (§7). Si tras **10 demos** al menos **3** se pierden por precio frente a Siigo o Alegra, evalúa la opción C (no la B) con esos datos. Ninguna de las dos se aplica sin tu aprobación.
4. **Sin descuentos adicionales** fuera del de fundador y el pago anual, como ya dice este plan.

**Decisión:** opción A aprobada el 25-11-2026. Cualquier cambio de precio posterior (incluida la opción C si se cumple la regla del punto 3) requiere una nueva aprobación.

---

## 5. Cobro y requisitos legales (Colombia)

Primeros 10 clientes: **cobro manual**. No integres pasarela de pagos en el código todavía.

1. **Inscríbete en el RUT** como persona natural con actividad económica de software/consultoría (códigos CIIU 6201 / 6202) y habilita la **facturación electrónica** (la DIAN ofrece un facturador gratuito). Evalúa con un contador el Régimen Simple de Tributación frente al ordinario, y si conviene constituir una SAS cuando superes ~5 clientes.
2. **Cuenta bancaria separada** para EDITH.
3. **Medios de cobro:** transferencia bancaria + link de pago de una pasarela local (Wompi, Mercado Pago, ePayco o PayU). Abre la cuenta tú mismo y genera links por factura.
4. **Documentos que necesitas antes del primer cobro** (borradores en `KIT-VENTAS.md`): propuesta de piloto, términos de servicio y acuerdo de tratamiento de datos (el cliente te entrega datos personales de *sus* clientes: eres encargado del tratamiento según la Ley 1581 de 2012). Haz revisar los términos por un abogado o contador antes de firmar el primer contrato anual.
5. **Automatizar el cobro** (suscripciones recurrentes desde la plataforma) solo cuando tengas ≥ 10 clientes pagando. Antes de eso, una factura mensual manual toma 15 minutos.

> Nada de esta sección es asesoría legal o tributaria; valida los pasos 1, 4 y la estructura societaria con un profesional.

---

## 6. Canales de adquisición

En orden de prioridad para los primeros 90 días (costo ≈ 0, tiempo alto):

1. **Red personal y referidos (semanas 1–2).** Lista de 50 personas que tengan o conozcan una pyme del ICP. Mensaje directo pidiendo una conversación de 20 minutos, no una venta.
2. **LinkedIn outbound (continuo).** 15 solicitudes de conexión diarias a gerentes de operaciones/generales de pymes de distribución y manufactura en tu ciudad; secuencia de 3 mensajes (ver kit).
3. **Contadores y consultores (desde la semana 3).** Comisión del 20 % del primer año por cliente referido que pague. Un contador atiende 20–50 pymes, casi siempre con Siigo o Alegra: el mensaje es que EDITH **no compite con su software ni con su trabajo**, sino que ordena la información operativa que les llega desordenada (guion en `KIT-VENTAS.md` §1). Son prospectos de alianza, no clientes, hasta que haya un acuerdo de referidos firmado.
   - **Condiciones de referidos (aprobadas el 25-11-2026):** 20 % de lo que el cliente referido pague por su plan mensual o anual durante sus primeros 12 meses. **El Piloto no cuenta** para la comisión. La comisión se paga **en los 30 días siguientes a cada pago recibido del cliente**; si el cliente no paga o cancela, no se genera comisión por los meses no pagados. Déjalo por escrito con cada contador antes de su primer referido (valida el documento con tu contador o abogado, como el resto de contratos del §5).
4. **Contenido (semanal, 1 publicación).** Casos reales anonimizados: "cómo una distribuidora pasó de 7 archivos de Excel a un solo lugar". Cada publicación termina con un llamado a la demo.
5. **Cámara de Comercio y gremios (mes 2–3).** Charlas gratuitas de 30 minutos sobre "orden de datos en la pyme"; capturas contactos en la charla.

No invertir en publicidad pagada hasta tener una tasa de cierre demostrada (≥ 25 % de demo a piloto).

---

## 7. Proceso de venta

```
Contacto → Conversación de descubrimiento (20 min) → Demo con datos de ejemplo (30 min)
→ Propuesta de piloto (en 24 h) → Piloto pagado (30 días) → Revisión de resultados → Plan mensual/anual
```

- **Descubrimiento:** confirmar dolor, quién decide, dónde están los datos hoy y cuántos registros hay. Si no hay dolor claro, no hagas demo.
- **Demo:** usa la empresa de demostración (`python scripts/seed_demo.py`, ver `backend/README.md`) y termina mostrando el grafo y el asistente. Cierra pidiendo un archivo real de muestra.
- **Piloto:** pago 100 % por adelantado. Carga sus datos con la importación CSV del panel. Agenda la reunión de cierre desde el primer día.
- **Conversión:** en la reunión de cierre presenta el informe de hallazgos y ofrece el plan anual con el piloto acreditado.

**Seguimiento de oportunidades:** las solicitudes de demo se borran a los 7 días por la política de privacidad. Copia cada solicitud calificada el mismo día a una hoja o CRM gratuito (HubSpot Free o la plantilla `plantillas/registro-oportunidades.xlsx`, ver `KIT-VENTAS.md` §7) con estado: *nuevo → contactado → demo → propuesta → piloto → cliente / perdido*. La política de privacidad (sección Conservación, actualizada el 25-11-2026) permite conservarlas en ese registro hasta 12 meses después del último contacto; las de clientes, mientras dure la relación comercial.

---

## 8. Metas y embudo (90 días)

| Etapa | Meta 90 días | Conversión supuesta |
|---|---|---|
| Contactos iniciados | 300 | — |
| Conversaciones de descubrimiento | 40 | 13 % |
| Demos | 20 | 50 % |
| Pilotos pagados | 5 | 25 % |
| Clientes en plan mensual/anual | 2–3 | 60 % |

**Métricas semanales (lunes, 15 minutos):** contactos nuevos, conversaciones, demos, pilotos, ingresos cobrados, MRR (ingreso mensual recurrente), clientes perdidos.

---

## 9. Proyección financiera (escenario base, 12 meses)

Supuestos: 1–2 pilotos nuevos por mes desde el mes 2; 60 % de pilotos convierte; mezcla 50/50 Esencial/Profesional (≈ COP 490.000 promedio); 3 % de cancelación mensual; un desarrollo a medida de COP 3.500.000 en los meses 6, 9 y 12 (incluido en "Ingreso del mes").

| Mes | Pilotos | Clientes activos | MRR (COP) | Ingreso del mes (COP) |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1.200.000 |
| 2 | 2 | 1 | 490.000 | 2.890.000 |
| 3 | 2 | 2 | 980.000 | 3.380.000 |
| 6 | 2 | 6 | 2.940.000 | 8.840.000 |
| 9 | 2 | 10 | 4.900.000 | 10.800.000 |
| 12 | 2 | 13 | 6.370.000 | 12.270.000 |

**Costos fijos mensuales estimados:** servidor y base de datos administrada COP 120.000–200.000, dominio y correo corporativo COP 40.000, contador COP 200.000–400.000, pasarela 2,5–3,5 % por transacción. Total ≈ **COP 400.000–650.000 / mes**. **Punto de equilibrio operativo: 2 clientes en Plan Profesional** (sin contar tu tiempo).

Escenario conservador (la mitad de pilotos y conversión): ~6 clientes y ≈ COP 3.000.000 de MRR al mes 12. Si al mes 4 no tienes 3 pilotos pagados, el problema es el mensaje o el ICP, no el producto: revisa las notas de las conversaciones antes de escribir código.

---

## 10. Plan de ejecución semana a semana

### Semanas 1–2: listo para vender
- [x] Importación masiva CSV en el panel (clientes, productos, bodegas). *(hecho en este cambio)*
- [x] Script de empresa de demostración. *(hecho)*
- [x] Sección de planes y piloto en la landing. *(hecho)*
- [x] Kit de ventas: guiones, mensajes, propuesta, objeciones. *(hecho, `KIT-VENTAS.md`)*
- [ ] **Tú:** publicar en producción con dominio propio y HTTPS siguiendo `docs/DESPLIEGUE.md` (configuración de Render incluida en `render.yaml`).
- [ ] **Tú:** correo con dominio propio (p. ej. `hola@tudominio.com`) y actualizar `frontend/src/siteConfig.ts`.
- [ ] **Tú:** RUT, facturación electrónica y cuenta de cobro (sección 5).
- [ ] **Tú:** lista de 50 contactos de la red personal y primeros 20 mensajes.

### Semanas 3–6: primeras ventas
- [ ] 10 conversaciones de descubrimiento y 5 demos.
- [ ] Primer piloto pagado.
- [ ] Reclutar 3 contadores/consultores como referidores.
- [ ] Producto: solo lo que bloquee un piloto en curso (candidatos probables: **varios usuarios por empresa** y **editar/eliminar registros**).

### Semanas 7–12: convertir y repetir
- [ ] 3 pilotos pagados más; primeros 2–3 clientes recurrentes.
- [ ] Primer caso de éxito publicado con permiso.
- [ ] Decidir la siguiente funcionalidad grande según lo que pidieron los pilotos (mejoras de inventario, importación desde software contable o asistente con IA).
- [ ] Si hay ≥ 5 clientes: límites por plan en el código y evaluar cobro recurrente automático.

---

## 11. Hoja de ruta de producto ligada a ingresos

| Prioridad | Funcionalidad | Desbloquea |
|---|---|---|
| 1 | Varios usuarios por empresa con roles | Plan Profesional creíble, ventas a equipos |
| 2 | Editar y eliminar registros; exportar a Excel | Uso diario real; objeción "¿y si me voy?" |
| 3 | Validar concurrencia de existencias y evaluar avisos automáticos de mínimo | Logística y distribución (ICP primario) |
| 4 | Plan y estado de suscripción por empresa, límites de registros | Cobro escalable |
| 5 | Asistente con IA sobre los datos de la empresa | Diferenciación y precio superior |

Cada fila se construye cuando un cliente que paga la necesita, no antes.

---

## 12. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Dependencia de una sola persona (tú) para ventas, soporte y desarrollo | Bloques fijos en la agenda: mañanas ventas, tardes producto. Máximo 8 pilotos simultáneos |
| El cliente percibe EDITH como "un Excel bonito" | Vender el servicio de orden y el informe de hallazgos, no las pantallas |
| Pérdida de datos de un cliente | Base de datos administrada con copias diarias antes del primer piloto |
| Prometer funciones que no existen | La landing ya distingue "Operativo" y "En desarrollo"; usa la misma tabla en las demos |
| Datos personales de terceros | Acuerdo de tratamiento de datos firmado antes de cargar cualquier archivo |
