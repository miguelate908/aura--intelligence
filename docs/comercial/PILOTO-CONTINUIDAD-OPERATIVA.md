# Piloto de continuidad operativa de 30 días

**EDITH Intelligence · Propuesta para distribuidores en Colombia**

**Inversión propuesta: COP $4.800.000 más IVA si aplica.** El precio cubre 30 días calendario, una sede, una aplicación crítica y una base de datos PostgreSQL asociada. La prestación es remota.

## Objetivo y alcance

Cuando el sistema de despachos deja de responder, el jefe de bodega necesita saber quién está atendiendo el incidente, qué parte del servicio está afectada y cuándo puede volver a operar. Durante el piloto, EDITH y el distribuidor pondrán a prueba ese recorrido completo.

En la reunión de inicio elegiremos **un proceso crítico de una sede**, por ejemplo la preparación de pedidos o el despacho de mercancía. Identificaremos la aplicación que lo soporta, su base PostgreSQL y un responsable de operaciones. Al cierre, el distribuidor tendrá evidencia de cuánto tardó el equipo en detectar, comunicar y recuperar una interrupción simulada, y de qué datos pudo recuperar desde una copia de seguridad.

## Plan de trabajo y entregables

| Periodo | Trabajo de EDITH | Entregable para el distribuidor |
|---|---|---|
| Días 1–5 | Identificar dependencias, horario operativo, responsables y consecuencias de una interrupción. Acordar con operaciones cómo reconocer que el proceso vuelve a funcionar. | Mapa de la aplicación y su base, directorio de escalamiento y ficha del proceso con una prueba funcional de recuperación. |
| Días 6–15 | Configurar dos comprobaciones autorizadas de solo lectura, una de la aplicación y otra de PostgreSQL. Definir el canal de avisos y la apertura de incidentes. | Historial de comprobaciones, alerta de prueba recibida y procedimiento de atención con responsables. |
| Días 16–25 | Ejecutar una interrupción simulada en pruebas y restaurar una copia autorizada de PostgreSQL en un entorno aislado. Validar la aplicación con una operación representativa, como consultar un pedido ficticio listo para despacho. | Bitácora del simulacro con horas de detección, aviso y recuperación. Acta de restauración con la fecha de la copia, la duración y el resultado de la validación. |
| Días 26–30 | Revisar los resultados con operaciones y tecnología, identificar el riesgo más importante y estimar el esfuerzo para corregirlo. | Informe ejecutivo, procedimiento de recuperación y plan de mejoras priorizado con responsable propuesto para cada acción. |

## Criterios de aceptación

| Criterio | Evidencia para darlo por cumplido |
|---|---|
| **Cobertura acordada** | El responsable del distribuidor valida por escrito la sede, el proceso, la aplicación, la base, los contactos y la prueba funcional elegida. |
| **Detección y aviso** | Las comprobaciones se ejecutan cada cinco minutos durante al menos diez días calendario. En el simulacro, el contacto designado recibe el aviso dentro de los diez minutos siguientes al inicio de la interrupción. El historial muestra la hora del fallo y la del aviso. |
| **Atención trazable** | El simulacro genera un incidente con responsable, hora de apertura, acciones realizadas y hora de cierre. Operaciones confirma el resultado de la prueba funcional acordada. |
| **Recuperación de datos comprobada** | Una copia de la base se restaura en el entorno aislado y supera las consultas de validación acordadas. El acta registra la antigüedad de la copia y el tiempo real de restauración. Los objetivos futuros de recuperación se fijarán con esas mediciones. |
| **Entrega y cierre** | EDITH entrega los documentos y realiza una sesión de transferencia. Cada criterio queda marcado como cumplido o pendiente, con su evidencia. Si una comprobación falla por una configuración a cargo de EDITH, el precio incluye su corrección y una repetición dentro del piloto. |

## Condiciones comerciales y operativas

- **Pago.** 50 % al inicio y 50 % contra entrega del informe y revisión conjunta de los criterios de aceptación. Cada pago corresponde a **COP $2.400.000** antes del IVA que aplique.
- **Atención.** El monitoreo automatizado opera de forma continua una vez habilitado. La atención humana se presta de lunes a viernes, de 8:00 a 17:00, hora de Colombia, excepto festivos. El simulacro se agenda dentro de esa franja.
- **Inicio.** Los 30 días cuentan desde la reunión de arranque, una vez disponibles el contacto de operaciones, el contacto técnico, los accesos autorizados, una copia de seguridad utilizable y el entorno aislado de restauración.
- **Protección de la operación.** Las comprobaciones en producción son de solo lectura. La interrupción simulada y la restauración se realizan en el entorno de pruebas. El informe registra resultados y tiempos sin incorporar datos de clientes o pedidos reales.
- **Costes y continuidad.** El precio incluye configuración, acompañamiento, simulacro, restauración de prueba e informe. El distribuidor aporta la infraestructura de pruebas. Cualquier consumo adicional de nube o licencia requiere aprobación previa. Al cierre podrá contratar por separado la operación mensual.

**Próximo paso:** agendar una reunión de alcance de 30 minutos con el jefe de operaciones y el responsable técnico. Para esa sesión basta con identificar la sede, la aplicación que detendría los despachos si fallara y quién administra su PostgreSQL.
