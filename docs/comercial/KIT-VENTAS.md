# EDITH Intelligence — Kit de ventas

Materiales listos para usar con el plan de `PLAN-COMERCIAL.md`. Reemplaza lo que está entre `[corchetes]`.

---

## 0. Mensaje base: complemento de Siigo y Alegra

Úsalo como idea central en todos los mensajes, demos y propuestas (ver `PLAN-COMERCIAL.md` §3.1):

> **"Siigo o Alegra llevan tu contabilidad. EDITH ordena y conecta lo que hoy vive en Excel: tus clientes, tus productos y tus bodegas. Nosotros cargamos los archivos; tú no cambias de sistema."**

- Di siempre "complementa", nunca "reemplaza" ni "se integra con" (la integración no existe).
- Si el prospecto no usa Siigo ni Alegra, nombra el software que use o di "tu software contable".

---

## 1. Mensajes de primer contacto

### Red personal (WhatsApp o correo)
> Hola [nombre], ¿cómo vas? Estoy lanzando EDITH, una herramienta para que las pymes tengan sus clientes, productos y bodegas organizados en un solo lugar, sin seguir peleando con archivos de Excel. Estoy buscando 5 empresas para un piloto con acompañamiento personal. ¿Conoces a algún gerente de una distribuidora, comercializadora o fábrica que viva ese problema? Me ayudaría muchísimo una presentación de 20 minutos.

### LinkedIn — secuencia de 3 mensajes
**Día 0 (con la solicitud de conexión):**
> Hola [nombre], trabajo con pymes de [sector] en [ciudad] ayudándoles a organizar la información de clientes, productos y bodegas. Me gustaría conectar.

**Día 2 (si acepta):**
> Gracias por conectar, [nombre]. Una pregunta rápida: en [empresa], ¿la información de clientes, productos y bodegas vive en un mismo sistema o en varios archivos? Estoy hablando con gerentes de operaciones para entender cómo lo manejan.

**Día 7 (si responde con un dolor):**
> Tiene mucho sentido. Eso es justo lo que resolvemos con EDITH: cargamos sus archivos por ustedes y en 30 días tienen todo conectado y consultable. ¿Te parece si te lo muestro en 30 minutos esta semana? [enlace de agenda]

### Contadores y consultores (canal de referidos del 20 %)

Un contador es un **prospecto de alianza**, no un cliente ni un socio, hasta que acepte por escrito las condiciones de referidos. El mensaje debe dejar claro que EDITH no toca su trabajo ni el software contable de sus clientes.

**Primer mensaje (WhatsApp, correo o LinkedIn):**
> Hola [nombre]. Sé que atiendes a varias pymes, seguramente con Siigo o Alegra. No te vengo a ofrecer otro programa contable: EDITH complementa ese software. Ellos siguen llevando la contabilidad contigo; nosotros ordenamos y conectamos lo que hoy tienen en Excel —clientes, productos y bodegas— y les entregamos un informe de calidad de esos datos. Eso también te ahorra a ti pedir y corregir archivos cada mes. Por cada cliente que recomiendes y contrate, te reconozco el 20 % de lo que pague el primer año. ¿Te muestro en 20 minutos cómo funciona?

**Si responde "mis clientes ya tienen Siigo/Alegra":**
> Justo por eso. No cambian nada de lo que ya usan contigo. Lo que ordenamos es la parte operativa que no está en el contable, o que está repetida en varios Excel: listas de clientes, catálogos de productos, un archivo por bodega. Si el software les permite exportar a Excel, cargamos ese archivo también.

**Si pregunta cuánto gana:**
> El 20 % de lo que el cliente pague por su plan el primer año; el piloto inicial no cuenta. Por ejemplo, un cliente en el Plan Profesional mensual paga COP 8.280.000 el primer año; tu parte serían COP 1.656.000. En el Esencial mensual serían COP 696.000. Te pago tu parte en los 30 días siguientes a cada pago que hace el cliente, y si el cliente no paga no hay comisión. Te lo dejo por escrito antes de que me presentes a nadie.

*(Cálculo: 20 % × mensualidad × 12. Si el cliente paga anual —10 mensualidades— la base es menor: COP 1.380.000 en Profesional y COP 580.000 en Esencial. Condiciones aprobadas el 25-11-2026 en `PLAN-COMERCIAL.md` §6: el Piloto no cuenta para la comisión, y cada pago al contador se hace en los 30 días siguientes a cada pago recibido del cliente.)*

**Cierre de la conversación con el contador:** pide que te presente a **una** pyme concreta que viva el problema, no una lista. Registra al contador en la hoja de oportunidades con canal `referido-contador`.

---

## 2. Guion de descubrimiento (20 minutos)

Objetivo: confirmar dolor, presupuesto y quién decide. **No hagas la demo en esta llamada.**

1. **Contexto (3 min):** "Cuéntame brevemente qué hace [empresa] y cómo está organizado el equipo."
2. **Situación actual (5 min):**
   - ¿Dónde guardan hoy la información de clientes, productos y bodegas?
   - ¿Cuántos archivos o sistemas distintos usan? ¿Quién los actualiza?
   - ¿Cuántos clientes, productos y bodegas tienen, más o menos?
3. **Dolor (5 min):**
   - ¿Cuándo fue la última vez que no encontraron un dato a tiempo? ¿Qué pasó?
   - ¿Cuántas horas a la semana se dedican a consolidar archivos?
   - Si esto siguiera igual un año más, ¿qué les costaría?
4. **Decisión (4 min):**
   - Además de ti, ¿quién participa en decidir una herramienta como esta?
   - ¿Han intentado resolverlo antes? ¿Qué pasó?
   - ¿Hay un presupuesto aproximado para mejorar esto este trimestre?
5. **Siguiente paso (3 min):** "Con lo que me cuentas, creo que te puedo mostrar algo útil. ¿Agendamos 30 minutos el [día] con [quien decide]?"

**Descalifica (y agradece) si:** no hay dolor concreto, no tienen datos, buscan un ERP completo o exigen IA como requisito principal.

---

## 3. Guion de demostración (30 minutos)

Prepara antes: `python scripts/seed_demo.py` e inicia sesión con la cuenta de demostración.

1. **(2 min) Recordar su dolor** con sus propias palabras de la llamada de descubrimiento.
2. **(5 min) Resumen:** panel con los totales. "Así se vería [empresa] el día 30."
3. **(8 min) Clientes, productos y bodegas:** búsqueda, paginación. Muestra la **importación desde CSV**: "Ustedes no digitan nada; nosotros cargamos sus archivos."
4. **(7 min) Grafo:** "Aquí ven cómo se conecta todo." Es el momento visual de la demo.
5. **(5 min) Consultas:** en el menú se llama Consultas. Pregunta "resumen de mi empresa", "productos con precio mayor a 10000" y "busca Ferretería". En la empresa de demostración el producto más caro vale 29.500, así que 100000 no devuelve nada. Pregunta también "¿qué productos debo reponer?": aparecen cuatro, y el café molido de 500 g está agotado (si la cuenta se creó antes del 28-12-2026, vuelve a ejecutar `seed_demo.py` con la versión actual: borra y recrea esa empresa). Después pregunta "¿cuánto hay de arroz?" (desde la versión del 30-12-2026): muestra las existencias por bodega de cada presentación. Aclara que funciona con consultas predefinidas, no con IA generativa.
6. **(3 min) Cierre:** "¿Me envías un archivo de muestra de clientes o productos? Con eso te preparo la propuesta del piloto en 24 horas."

Muestra la sección "Estado del producto" si preguntan por algo que no existe. Nunca digas "eso ya casi está".

---

### Seguimiento después de la demostración

Envíalo el mismo día. Pide una muestra de archivos, no una decisión: quien la envía tiene un problema real.

> Gracias por tu tiempo, [nombre]. Me quedo con esto: [problema, con sus palabras]. Para decirte con franqueza si el piloto te sirve, envíame dos archivos: las existencias de dos bodegas. Borra antes precios, clientes y cualquier dato personal. Te respondo en dos días hábiles con los códigos que parecen repetidos y lo que no cuadra. Sin costo ni compromiso.

**Si no responde en tres días hábiles (un solo recordatorio):**
> Hola, [nombre]. ¿Pudiste mirar lo de los dos archivos? Si no es prioridad ahora, dímelo sin problema y lo retomamos cuando te sirva.

Después del recordatorio, no insistas. Registra el resultado en la hoja de oportunidades (§7): una muestra recibida es una oportunidad, no un cliente.

---

## 4. Plantilla de propuesta de piloto

> **Propuesta de piloto EDITH Intelligence para [Empresa]**
> Fecha: [fecha] · Válida por 15 días
>
> **Situación actual.** [2–3 frases con lo que dijeron en el descubrimiento: archivos, horas perdidas, consecuencias.]
>
> **Objetivo del piloto.** En 30 días, tener los clientes, productos y bodegas de [Empresa] centralizados y conectados en EDITH, y entregar un informe de hallazgos sobre la calidad y organización de sus datos.
>
> **Alcance.**
> - Carga inicial desde Excel/CSV de hasta 5.000 registros.
> - Configuración de la cuenta de [Empresa].
> - Dos sesiones de trabajo: arranque (semana 1) y revisión de resultados (semana 4).
> - Informe de hallazgos: duplicados, campos incompletos, relaciones detectadas y recomendaciones.
>
> **Fuera del alcance.** Integraciones con otros sistemas, inventario con cantidades, varios usuarios por empresa, funciones de inteligencia artificial.
>
> **Inversión.** COP 1.200.000 + IVA si aplica, pago anticipado. El 100 % se descuenta del primer año si [Empresa] contrata un plan anual dentro de los 15 días siguientes al cierre del piloto.
>
> **Cronograma.**
> | Semana | Actividad |
> |---|---|
> | 1 | Sesión de arranque y entrega de archivos |
> | 2 | Carga y depuración de datos |
> | 3 | Uso por el equipo de [Empresa], ajustes |
> | 4 | Informe de hallazgos y reunión de cierre |
>
> **Datos personales.** [Empresa] es responsable del tratamiento de los datos que entrega; EDITH actúa como encargado y los usa únicamente para prestar el servicio, según el acuerdo de tratamiento de datos anexo.
>
> **Aceptación.** Nombre, cargo, fecha y firma.

---

## 5. Respuestas a objeciones

| Objeción | Respuesta |
|---|---|
| "Es muy caro." | "¿Cuántas horas a la semana dedican hoy a consolidar archivos? A [valor hora], el Plan Profesional se paga con [X] horas al mes. Además, el piloto se descuenta si continúan." |
| "¿Por qué pago más que por Siigo / Alegra?" | "Porque no es lo mismo y no lo reemplaza. Su Siigo o Alegra hace su contabilidad y su facturación, y lo debe seguir usando. Con EDITH paga que alguien cargue, depure y mantenga ordenados sus clientes, productos y bodegas que hoy están en Excel: en el Esencial hacemos nosotros una recarga cada mes. La comparación justa no es contra otro programa, sino contra las horas que su equipo pasa juntando archivos. ¿Cuántas son a la semana?" *Luego haz la cuenta en voz alta: horas al mes × [valor hora] frente a COP 290.000. Si la cuenta no da, no insistas: ofrece el Piloto como prueba acotada o descalifica.* |
| "Ya tenemos Excel." | "Exacto, y lo seguirán usando si quieren. EDITH no reemplaza su Excel: lo conecta, para que dejen de buscar en siete archivos." |
| "Ya tenemos un software contable / ERP." | "Ese software lleva la contabilidad; EDITH da la visión operativa de clientes, productos y bodegas que normalmente queda fuera. No hay que cambiar nada de lo que ya usan." |
| "Siigo / Alegra ya maneja inventario y bodegas." | "Si su equipo ya lleva ahí clientes, productos y bodegas al día, probablemente no nos necesita para eso, y se lo digo con franqueza. ¿Hoy todo está ahí, o todavía hay archivos de Excel aparte?" *Si todo está en el contable, agradece y descalifica. El panel registra cantidades y mínimos por bodega. El piloto de organización de datos tiene el alcance de la propuesta del §4.* |
| "¿Se conecta con mi Siigo / Alegra?" | "Hoy no hay una conexión automática. Si su software le deja exportar a Excel o CSV, cargamos ese archivo; lo probamos con un archivo suyo antes de proponerle nada." |
| "¿Tiene inteligencia artificial?" | "Hoy tiene un asistente de consultas con reglas, que responde preguntas frecuentes al instante. La IA está en la hoja de ruta, y los clientes del piloto deciden qué se construye primero." |
| "¿Y si después me quiero ir?" | "Sus datos son suyos. Al terminar les entregamos todo en Excel." *(En el panel, **Exportar CSV** en Clientes, Productos y Bodegas descarga cada lista en un archivo que Excel abre directamente.)* |
| "¿Es seguro?" | "Cada empresa solo ve sus propios datos, el acceso exige contraseña de 12 caracteres y la sesión caduca a los 30 minutos. No declaramos certificaciones que no tenemos." |
| "Déjame pensarlo." | "Claro. ¿Qué necesitarías ver para decidir? ¿Agendamos 15 minutos el [día] para resolverlo con [quien decide]?" |

### Cuenta de horas para 2027

Úsala con «Es muy caro» y «¿Por qué pago más…?». Pregunta primero las horas y **haz la cuenta con el dato del cliente**; si no lo da, usa la referencia.

- **Valor hora** = costo mensual del trabajador para la empresa ÷ 210.
- **Referencia 2027: COP 14.349 por hora.** Es el costo de un trabajador con salario mínimo: COP 3.013.294 al mes, con empresa exonerada de aportes a salud, SENA e ICBF y riesgo laboral I. No incluye dotación ni recargos ([Valora Analitik, 22-12-2026](https://www.valoraanalitik.com/salario-minimo-de-2027-empresas-tendran-que-pagar-mas-de-3-millones-por-cada-trabajador-estas-son-las-cuentas/)).

| Oferta | Precio | Horas que debe ahorrar para pagarse |
|---|---|---|
| Plan Esencial | COP 290.000 al mes | 21 al mes (unas 5 por semana) |
| Plan Profesional | COP 690.000 al mes | 49 al mes (unas 11 por semana) |
| Piloto | COP 1.200.000, una vez | 84 en total |

**Cómo leerla.** Con salario mínimo, el Profesional no se paga solo con horas salvo que dediquen unas 11 por semana a juntar archivos. Si dedican menos, no fuerces la cuenta: pregunta por compras repetidas o ventas perdidas y usa solo las cifras que te dé el cliente, u ofrece el Esencial. Si quien consolida gana más, las horas necesarias bajan: con un costo de COP 6.000.000 al mes, el Profesional se paga con 25.

Son horas por ahorrar, no un ahorro prometido: EDITH todavía no tiene clientes con resultados medidos.

---

## 6. Correo de cierre del piloto

> Asunto: Resultados del piloto EDITH — [Empresa]
>
> Hola [nombre],
>
> En estos 30 días cargamos [N] clientes, [N] productos y [N] bodegas, detectamos [N] registros duplicados y [N] relaciones entre clientes y productos que antes no eran visibles. Adjunto el informe completo.
>
> Para seguir, propongo el Plan [Profesional] anual: COP [10 × mensualidad] (dos meses gratis), del cual descontamos los COP 1.200.000 del piloto. ¿Te parece si lo revisamos el [día] a las [hora]?
>
> Gracias por la confianza,
> [tu nombre]

---

## 7. Registro de oportunidades

Columnas mínimas para tu hoja o CRM: fecha · empresa · contacto · cargo · canal · sector · tamaño · dolor principal · estado · próximo paso · fecha del próximo paso · valor estimado.

Estados: `nuevo → contactado → descubrimiento → demo → propuesta → piloto → cliente` / `perdido (motivo)`.

Revisa la hoja cada lunes: ninguna oportunidad activa debe quedar sin "próximo paso" con fecha.

**Plantilla lista:** `docs/comercial/plantillas/registro-oportunidades.xlsx`. Tiene estas columnas más canal y referidor, software contable (Siigo, Alegra…), fecha de la demo, plan propuesto y motivo de pérdida. Calcula sola el valor estimado del primer año, la comisión del contador, el vencimiento del registro del referido a 90 días y una alerta cuando falta el próximo paso o ya venció. La hoja «Resumen» compara el embudo con las metas del `PLAN-COMERCIAL.md` §8 y aplica la regla de las 10 demos del §4.1.

**No subas al repositorio la copia con datos reales.** Contiene datos personales (Ley 1581 de 2012): guarda tu copia en un lugar privado y deja aquí solo la plantilla vacía.

**Conservación (política de privacidad, 25-11-2026):** borra cada oportunidad que no sea cliente 12 meses después de su «Fecha del último contacto»; la columna «Alerta» lo avisa. Los datos de clientes se conservan mientras dure el contrato. Si alguien pide que borremos sus datos, bórralo aunque no se haya cumplido el plazo. A un contador referidor solo se le informa si su referido contrató y cuánto pagó.

---

## 8. Borrador de acuerdo de referidos (contadores y consultores)

> **Borrador para revisión.** No es asesoría legal ni tributaria. Hazlo revisar por tu contador o abogado antes de firmar el primero (ver `PLAN-COMERCIAL.md` §5). Las condiciones de comisión son las aprobadas el 25-11-2026 (`PLAN-COMERCIAL.md` §6); la vigencia del registro (90 días), la duración (un año), el preaviso (30 días) y la cláusula de controversias (30 días de arreglo directo y luego centro de conciliación) también quedaron aprobados ese día. Lo que está entre `[corchetes]` son datos que debes completar en cada acuerdo.

> **ACUERDO DE REFERIDOS — EDITH INTELLIGENCE**
>
> Entre **[tu nombre completo o razón social]**, identificado con [C.C./NIT] [número], en adelante **EDITH**, y **[nombre del contador o consultor]**, identificado con [C.C./NIT] [número], en adelante **EL REFERIDOR**, se celebra este acuerdo el [fecha], en [ciudad].
>
> **1. Objeto.** EL REFERIDOR podrá presentar a EDITH empresas interesadas en sus servicios. EDITH pagará una comisión por cada empresa referida que contrate y pague un plan, en los términos de este acuerdo.
>
> **2. Cómo se registra un referido.** El referido existe solo cuando EL REFERIDOR envía a EDITH, por escrito (correo o WhatsApp), el nombre de la empresa y de la persona de contacto, y EDITH confirma por escrito que esa empresa no estaba ya en su registro de oportunidades. Si la empresa ya estaba registrada, no se genera comisión. El registro vale por **noventa (90) días**: si en ese plazo la empresa no contrata un plan, el referido vence. EL REFERIDOR puede volver a registrarlo después.
>
> **3. Comisión.** EDITH pagará a EL REFERIDOR el **veinte por ciento (20 %)** de los valores efectivamente pagados por la empresa referida por su **Plan Esencial o Plan Profesional**, mensual o anual, durante los **doce (12) primeros meses** contados desde el inicio de ese plan. La base de cálculo excluye el IVA [*confirmar con tu contador*].
>
> **4. Pagos que no generan comisión.** No generan comisión: (a) el **Piloto EDITH 30 días**, incluido el valor del Piloto que se acredite al plan anual; (b) los desarrollos a medida; (c) los pagos recibidos después de los doce primeros meses; (d) los valores que EDITH devuelva o no logre cobrar.
>
> **5. Forma y plazo de pago.** EDITH pagará la comisión dentro de los **treinta (30) días calendario siguientes a cada pago efectivamente recibido** de la empresa referida, mediante transferencia a la cuenta que indique EL REFERIDOR. Si la empresa no paga, se atrasa o cancela, no se causa comisión por los períodos no pagados. Si la empresa paga un año por adelantado, la comisión se calcula sobre ese pago y se paga en el mismo plazo.
>
> **6. Documentos y tributos.** Para cada pago, EL REFERIDOR entregará a EDITH factura electrónica o documento soporte / cuenta de cobro, según su régimen tributario. EDITH aplicará las retenciones que exija la ley. Cada parte responde por sus propios impuestos. [*Confirmar con tu contador qué documento y qué retenciones aplican.*]
>
> **7. Independencia.** EL REFERIDOR actúa de forma independiente. Este acuerdo no crea relación laboral, sociedad, agencia comercial ni representación. EL REFERIDOR no puede firmar contratos, fijar precios, ofrecer descuentos ni recibir pagos a nombre de EDITH.
>
> **8. Qué puede y qué no puede decir EL REFERIDOR.** Puede describir EDITH como un servicio y una herramienta que ordena y conecta clientes, productos y bodegas, como complemento del software contable de la empresa. **No puede** afirmar que EDITH se integra con Siigo, Alegra u otro software, que el piloto incluye la operación del inventario, que usa inteligencia artificial, ni ofrecer funciones o precios distintos a los publicados por EDITH. EDITH le entregará el material de presentación vigente.
>
> **9. Datos personales y confidencialidad.** Cada parte trata los datos personales que reciba conforme a la Ley 1581 de 2012 y sus normas reglamentarias. EL REFERIDOR solo compartirá datos de contacto de personas que hayan aceptado ser contactadas por EDITH. EDITH no compartirá con EL REFERIDOR la información de negocio de la empresa referida (clientes, productos, bodegas, precios) sin autorización escrita de esa empresa. Ambas partes mantendrán confidencial la información de la otra parte que no sea pública.
>
> **10. No exclusividad.** Ninguna parte tiene exclusividad. EL REFERIDOR puede recomendar otros servicios y EDITH puede tener otros referidores.
>
> **11. Duración y terminación.** Este acuerdo dura **un (1) año** y se renueva automáticamente por períodos iguales, salvo aviso escrito de cualquiera de las partes con **treinta (30) días** de anticipación. Si el acuerdo termina, EDITH seguirá pagando la comisión de los referidos que ya hayan contratado un plan, hasta completar sus doce primeros meses.
>
> **12. Cambios.** Cualquier cambio en la comisión o en estas condiciones debe constar por escrito y firmado por ambas partes. Los cambios no afectan a los referidos que ya hayan contratado un plan.
>
> **13. Ley y controversias.** Se rige por la ley colombiana. Las partes intentarán resolver cualquier diferencia de forma directa durante **treinta (30) días** calendario. Si no llegan a un acuerdo, acudirán a conciliación en un **centro de conciliación de [ciudad]**, antes de cualquier otra vía.
>
> **Firmas.**
> EDITH: [nombre], [C.C./NIT], firma, fecha.
> EL REFERIDOR: [nombre], [C.C./NIT], firma, fecha.

**Antes de enviarlo a un contador:**
1. Completa los datos entre `[corchetes]`: partes, identificación, fecha y ciudad (también la del centro de conciliación de la cláusula 13).
2. Confirma con tu contador si la comisión se calcula antes o después de IVA, qué documento te debe entregar el referidor y qué retenciones aplicas.
3. Registra cada contador en la hoja de oportunidades (§7) con canal `referido-contador` y estado `alianza propuesta` → `alianza firmada`. Hasta que firme, es un prospecto de alianza, no un socio.

---

## 9. Autorización para solicitudes anteriores al cambio de política

**A quién aplica.** Solo a quien envió el formulario de demo **antes** de que se publicara la política de privacidad actualizada (sección Conservación). Esas personas aceptaron la política anterior, que decía que su solicitud se borraba a los 7 días. Sin su autorización no se copian al registro de oportunidades.

El corte es el **25 de noviembre de 2026 a las 16:47:36 en Bogotá** (`2026-11-25T21:47:36Z`), cuando se registró el despliegue exitoso de la política. [Registro del despliegue](https://api.github.com/repos/miguelate908/aura--intelligence/deployments/8070290879/statuses)

- **Pedir autorización** identifica solicitudes anteriores al instante de corte.
- Desde el instante exacto del corte, la solicitud queda sin esa marca. La fecha por sí sola no acredita una autorización individual.
- **Revisar autorización** indica una fecha ausente, inválida o sin zona horaria. Verifica la autorización antes de copiar los datos.

**Cuándo enviarlo.**

- **Solicitud que aún está en el panel** (menos de 7 días): responde a su solicitud y pide la autorización en el mismo correo.
- **Solicitud que ya se borró del panel:** solo puedes escribir si conservas el correo de notificación. Responde a la solicitud que hizo; es la finalidad para la que dio sus datos. No uses ese correo para nada más.
- Envía **un solo correo**. Si no responde, no insistas y no copies sus datos al registro.

**Asunto:** Tu solicitud de demostración de AURA Intelligence

> Hola [nombre],
>
> Gracias por pedir una demostración de AURA el [fecha de la solicitud]. Me gustaría mostrarte cómo [empresa] podría tener sus clientes, productos y bodegas en un solo lugar, como complemento de su software contable. ¿Te sirve una llamada de 30 minutos el [día] a las [hora], o prefieres proponer otro momento?
>
> Antes de seguir, necesito tu autorización para una cosa. Cuando nos escribiste, nuestra política decía que borraríamos tu solicitud a los 7 días. Para poder darte seguimiento, queremos guardar tu nombre, cargo, empresa, sector, tamaño y necesidad en nuestro registro privado de seguimiento comercial. Los conservaríamos hasta 12 meses después de nuestro último contacto y luego los borraríamos. No los compartimos con terceros. Si en algún momento quieres que los borremos, basta con escribirnos.
>
> Si estás de acuerdo, respóndeme **«Sí, autorizo»**. Si no respondes o prefieres que no los guardemos, no los guardaremos, y eliminaré también este correo cuando termine de atender tu solicitud.
>
> Puedes leer la política actualizada en [dirección de la web]/privacidad.
>
> Un saludo,
> [tu nombre]
> AURA Intelligence · [correo de contacto]

**Después de enviarlo:**

1. **Si responde «Sí, autorizo» (o una aceptación igual de clara):** copia la oportunidad al registro (§7). En «Notas» escribe `Autorización de conservación: [fecha], por correo` y guarda su respuesta como prueba (Ley 1581 de 2012). La «Fecha del último contacto» es la de su respuesta.
2. **Si pide una demo pero no responde sobre la autorización:** atiende la demo, pero no la copies al registro hasta que lo autorice. Puedes pedírselo de nuevo en la llamada y anotar la respuesta.
3. **Si no responde o dice que no:** no la copies. Borra el correo de notificación cuando termine de atender la solicitud.

> Antes de enviarlo, completa los `[corchetes]` y revisa que la política actualizada ya esté publicada en la web. Este correo forma parte del borrador de política y debe revisarlo el mismo profesional que revise la política.
