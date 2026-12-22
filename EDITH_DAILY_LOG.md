# EDITH — Registro diario

## 2026-12-22 — Supervisión diaria: informe de diferencias del conteo físico

Rama `claude/laughing-curie-9eyk1o`, creada desde `master` (`0abc53f`), sin fusionar. Informe completo: [`docs/bitacora/2026-12-22.md`](docs/bitacora/2026-12-22.md). Resultado de la supervisión: 70 de 70 pruebas pasan, la compilación es correcta, la API responde contra PostgreSQL y producción está al día en `0abc53f`. Se corrigió un aviso moderado en `semver` (6.3.2), que solo se usa al compilar. Mejora del día: al reimportar un conteo, Inventario muestra y descarga las diferencias, y el historial guarda el resumen.

## 2026-12-21 — Supervisión diaria: hoja de conteo físico reimportable

Rama `claude/laughing-curie-oq1wht`, creada desde `master` (`7ef434d`), sin fusionar. Informe completo: [`docs/bitacora/2026-12-21.md`](docs/bitacora/2026-12-21.md). Resultado de la supervisión: 69 de 69 pruebas pasan, la compilación es correcta, las auditorías no muestran vulnerabilidades, la API responde contra PostgreSQL y producción está en `ae84004`. Mejora del día: un botón «Exportar hoja de conteo» en Inventario genera un CSV que se puede reimportar.

## 2026-12-19 — EDITH-001-C: consolidación controlada

- Rama `edith/core-consolidation` desde `26a7defaa3d4929df2037a5db604ad44bc4ac81f`, sin fusionar.
- SKU visible en las respuestas de reposición; consultas de importación limitadas por empresa en producto y bodega; HTTP 409 y rollback ante conflictos de integridad.
- Pruebas de regresión para SKU, aislamiento, bodegas ambiguas y rollback de existencias y eventos. CI ampliada a toda la suite backend.
- Validación funcional pendiente de los resultados de CI del PR en borrador. No se autoriza despliegue ni modificación de bases de datos de producción.

## 2026-12-19 — Despliegue manual de `ae84004` en producción

Render publicó el commit [`ae84004` de `master`](https://github.com/miguelate908/aura--intelligence/commit/ae8400453e4fb120a6c78f6615b6a3bc526d2012) mediante un despliegue manual del servicio `aura-intelligence`. El despliegue terminó el 19 de diciembre a las 10:26:19, hora de Bogotá (15:26:19 UTC), y quedó en estado `live`. [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dcja3m6k1f9s73aj6vo0). Reemplaza a `976666c` (06-12) e incluye los PR #83, #85 y #86: rutas del panel con barra final, «Consultas» en lugar de «Asistente IA», nombres y relaciones del grafo en español y lista de relaciones del grafo legible en el móvil.

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 `{"status":"ok"}` | 200 |
| `/health/db` | 200 `{"status":"ok","database":"ok"}` | 200 |

El JavaScript publicado (`/static/assets/index-DX9Lz0ew.js`) contiene los textos nuevos «Ver relaciones en lista» y «Consultando». Auto-Deploy sigue en **Off**. Después de este despliegue se fusionó en `master` el PR #87 (`7ef434d`), junto con las ramas del 07 al 10-12 que integra. Ese código **no está en producción**: requiere otro despliegue manual. El detalle de la supervisión del día está en [`docs/bitacora/2026-12-19.md`](docs/bitacora/2026-12-19.md).

## 2026-12-10 — Supervisión diaria: importar existencias desde CSV

Rama `claude/laughing-curie-arg6e9`, creada sobre la del 09-12 (`claude/laughing-curie-uoktj0`), sin fusionar. Informe completo: [`docs/bitacora/2026-12-10.md`](docs/bitacora/2026-12-10.md).

- Producción sana (`/health` y `/health/db` 200). 65/65 pruebas, `pip-audit` y `npm audit` limpios. El flujo de la demo se verificó en PostgreSQL 16.
- Mejora: `POST /import/inventory` y el control «Importar existencias desde CSV» en Inventario, portados de `1ymzk3`. Se corrigió un fallo: un Mínimo vacío ya no borra el mínimo configurado y una fila sin cantidad se rechaza.
- Al fusionar esta rama quedan sustituidas las 8 ramas diarias pendientes. No se borró ninguna.
- Clientes confirmados: ninguno. Ingresos: COP 0.

## 2026-12-09 — Supervisión diaria: integración de las ramas del 06, 07 y 08-12

Rama `claude/laughing-curie-uoktj0` desde `master` (`1934206`), sin fusionar. Informe completo: [`docs/bitacora/2026-12-09.md`](docs/bitacora/2026-12-09.md).

- **Estado:** producción responde 200 en `/health` y `/health/db`; HSTS activo, sin CSP. 60/60 pruebas (Python 3.11, `-W error`), `pip-audit` y `npm audit` sin vulnerabilidades, frontend compila. Flujo verificado en PostgreSQL 16 local sin errores 500.
- **Hallazgo:** 7 ramas diarias sin fusionar desde el 02-12; el asistente de stock se implementó 4 veces y la importación de existencias, 2.
- **Mejora:** esta rama reúne sin cambios de código `y0vvcq` (duplicados con distinto SKU), `69v5y4` (lista de reposición exportable) y `m4then` (asistente «¿qué debo reponer?»). Se recomienda fusionarla y dar por sustituidas `hlsl85`, `squkzu` y `rr4vw6`. De `1ymzk3` solo falta rescatar la importación de existencias. No se borró ninguna rama.
- **Clientes confirmados:** ninguno. **Ingresos:** COP 0. No se contactó ni publicó nada.

## 2026-12-08 — Supervisión diaria y detección de productos duplicados con distinto SKU

Rama `claude/laughing-curie-y0vvcq` desde `master` (`1934206`), sin fusionar. Informe completo: [`docs/bitacora/2026-12-08.md`](docs/bitacora/2026-12-08.md).

- **Estado:** 55/55 pruebas (Python 3.11), CI equivalente 24/24, frontend compila, `pip-audit` y `npm audit` sin vulnerabilidades. Flujo completo verificado en PostgreSQL 16 local, sin errores 500. Producción (`976666c`) responde 200 en `/health` y `/health/db`. HSTS ya activo; falta CSP.
- **Mejora:** «Revisa la calidad de mis datos» señala ahora los productos con nombre equivalente y SKU distinto (por ejemplo, `TOR-001` «caja x100» y `TOR-002` «caja 100»). Respeta el aislamiento por empresa y tarda unos 0,1 s con 5.000 productos.
- **Clientes confirmados:** ninguno. **Ingresos:** COP 0. No se contactó ni publicó nada.

## 2026-12-07 — Supervisión diaria: el asistente responde «¿qué debo reponer?»

La rama `claude/laughing-curie-m4then` está pendiente de revisión. El informe completo está en [`docs/bitacora/2026-12-07.md`](docs/bitacora/2026-12-07.md).

En producción, el despliegue `976666c` está `live` y `/health` y `/health/db` responden 200. Con Python 3.11 pasan las 59 pruebas. El frontend compila y `pip-audit` y `npm audit` no encuentran vulnerabilidades. Antes de este cambio, el asistente respondía a «productos con stock bajo» con la lista de productos recientes. Ahora contesta con las existencias que están en el mínimo o por debajo, con los agotados primero y filtradas por empresa. Se comprobó con PostgreSQL 16. Clientes confirmados: ninguno. Ingresos: COP 0.

## 2026-12-06 — Despliegue manual de `976666c` en producción

Render publicó el commit [`976666c` de `master`](https://github.com/miguelate908/aura--intelligence/commit/976666c35edc602fd1b0f93c4189aa8484392986) mediante un despliegue manual del servicio `aura-intelligence` y lo marcó como `Live`. [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dcap1g0jo6nc73c5ulmg).

Tras la publicación se verificó que la [portada de producción](https://www.edith-intelligence.com/) mostraba el encabezado «Servicios tecnológicos para organizar tu operación.» y las cinco líneas de negocio de EDITH (Solutions, Systems, Intelligence, Continuity y Partners).

| Comprobación en producción | Estado HTTP | Respuesta |
|---|---|---|
| GET `/health` | 200 | `{"status":"ok"}` |
| GET `/health/db` | 200 | `{"status":"ok","database":"ok"}` |

Después del despliegue se confirmó que **Auto-Deploy** seguía en **Off** para la rama `master`. [Configuración del servicio](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/settings).

## 2026-12-06 — Estrategia de servicios tecnológicos preparada para revisión

Base de trabajo `master` en `464b07f`. La portada y el [portafolio corporativo](docs/ESTRATEGIA-EDITH.md) presentan cinco líneas de negocio. El plan y el kit comercial distinguen las existencias implementadas del alcance del piloto de datos. La hoja de ruta recoge los criterios para evaluar IA, continuidad y alianzas. Se conservaron las tarifas documentadas y se identificaron las comisiones adicionales pendientes de formalización.

En una copia aislada pasaron las 54 pruebas del backend con SQLite en memoria. La compilación del frontend completó TypeScript y Vite. Chrome local renderizó la portada con las cinco líneas, los precios y el formulario, además de las rutas de acceso y privacidad. La prueba de navegación no envió solicitudes comerciales.

Pendiente de decisión del fundador sobre la publicación de la rama. La fusión, el despliegue y cualquier contacto comercial requieren aprobación específica.

## 2026-12-06 — Supervisión diaria y lista de reposición en Inventario

**Rama:** `claude/laughing-curie-69v5y4`, creada desde `master` (`464b07f`). Está sin fusionar y requiere tu revisión. No se envió ni se publicó nada.

### Supervisión

| Verificación | Resultado |
|---|---|
| Render, servicio `aura-intelligence` | Despliegue de `464b07f` en estado `live`, terminado el 5-12-2026 a las 20:59:52 UTC. Ese despliegue no estaba anotado en este registro. |
| `/health` y `/health/db` (GET y HEAD) | 200; `/health/db` devuelve `{"status":"ok","database":"ok"}`, así que la conexión a PostgreSQL funciona |
| `/auth/config` | `registration_enabled: false` |
| Pruebas del backend (`pytest`) | 54 passed |
| `pip check` / `pip-audit -r requirements.txt` | Sin conflictos / sin vulnerabilidades conocidas |
| `npm ci` + `npm run build` (incluye `tsc`) | Compila sin errores |
| `npm audit` | 0 vulnerabilidades |
| PR abiertos | Ninguno |

Observación menor: `HEAD /auth/config` responde 405. No afecta a los monitores, que usan `/health`.

### Mejora: lista de reposición exportable

- **Objetivo.** El encargado de compras de un distribuidor sabe qué pedir sin tener que copiar a mano la tabla de inventario.
- **Justificación.** El panel ya marcaba el "stock bajo", pero no había forma de filtrarlo ni sacarlo del sistema. Esta lista convierte el dato en una acción de compra y sirve para mostrar valor en las demos a distribuidores, que son el cliente ideal del plan comercial. Solo cambia el frontend; no hay cambios en la base ni en la API.
- **Cambios en `frontend/src/pages/Inventory.tsx`.**
  - Casilla "Solo por reponer (N)", que filtra la tabla a las filas con existencias en el mínimo o por debajo, con la misma regla que el resumen del panel.
  - Columna "Faltante" (mínimo − existencias, nunca negativa) y estado "Agotado" cuando las existencias son 0.
  - Botón "Exportar lista de reposición", que descarga `reposicion-AAAA-MM-DD.csv` con SKU, producto, bodega, existencias, mínimo, faltante y estado. Usa el mismo formato CSV que el resto del panel (`;`, BOM para Excel y neutralización de fórmulas).
- **Criterio de aceptación.** Con tres productos en una bodega (0/5, 3/10 y 50/10), el filtro muestra 2 filas, y el CSV contiene exactamente esas 2 filas, con faltantes 5 y 7 y estados "Agotado" y "Stock bajo". Se comprobó con `uvicorn` local (SQLite temporal) y Chromium: se cumplió y no hubo errores en la consola.

### Comercial, monetización y finanzas

- **Acción comercial propuesta.** Agregar la lista de reposición al guion de demostración para distribuidores: cargar productos y bodegas con los CSV de `docs/comercial/plantillas/demo/`, registrar dos existencias bajo el mínimo y exportar la lista. Así la demo termina con un resultado que el prospecto se lleva en Excel. Requiere tu aprobación antes de usarla con un prospecto.
- **Clientes confirmados:** ninguno. **Ingresos registrados:** COP 0. No se contactó a ninguna empresa.
- **Costos.** Sin cambios en la infraestructura declarada en `render.yaml` (web `starter` y PostgreSQL `basic-256mb`). No se hicieron compras ni suscripciones.

## 2026-12-05 — Despliegue de `f94009a` en Render

Render completó el despliegue del commit `f94009a` de `master` el 5 de diciembre a las 15:52:36, hora de Bogotá (20:52:36 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dca7im49v7es73fh8j5g).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-05 — Despliegue de `5114388` en Render

Render completó el despliegue del commit `5114388` de `master` el 5 de diciembre a las 15:03:35, hora de Bogotá (20:03:35 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dca6rhe7bikc739hso2g).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-04 — Despliegue de `4c9bc77` en Render

Render completó el despliegue del commit `4c9bc77` de `master` el 4 de diciembre a las 17:03:40, hora de Bogotá (22:03:40 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc9jgnpsrm7s73escpe0).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `5045f0b` en Render

Render completó el despliegue del commit `5045f0b` de `master` el 2 de diciembre a las 21:32:18, hora de Bogotá (3 de diciembre a las 02:32:18 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc8d8l67bikc73aom0vg).

El 4 de diciembre se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `3ce9e65` en Render

Render completó el despliegue del commit `3ce9e65` de `master` el 2 de diciembre a las 21:23:47, hora de Bogotá (3 de diciembre a las 02:23:47 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc8d4vcipgvc73bruong).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `507e4a6` en Render

Render completó el despliegue del commit `507e4a6` de `master` el 2 de diciembre a las 21:08:30, hora de Bogotá (3 de diciembre a las 02:08:30 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc8ctojtqb8s73co7q7g).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `ed0646f` en Render

Render completó el despliegue del commit `ed0646f` de `master` el 2 de diciembre a las 16:25:01, hora de Bogotá (21:25:01 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc88osajnfac73eun65g).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `7f41f95` en Render

Render completó el despliegue del commit `7f41f95` de `master` el 2 de diciembre a las 10:03:39, hora de Bogotá (15:03:39 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc8365e7bikc73derq0g).

Tras el despliegue se verificaron ambas rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `240a433` en Render

Render completó el despliegue del commit `240a433` de `master` el 2 de diciembre a las 09:44:41, hora de Bogotá (14:44:41 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc82t640916s739vb5cg).

Tras el despliegue se comprobaron las dos rutas de salud en producción.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-02 — Despliegue de `4a519f8` en Render

Render completó el despliegue del commit `4a519f8` de `master` el 2 de diciembre a las 09:36:56, hora de Bogotá (14:36:56 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc82pjhsrm7s73attrm0).

Tras el despliegue se verificaron ambas rutas en producción mediante solicitudes de solo lectura.

| Ruta | GET | HEAD |
|---|---|---|
| `/health` | 200 OK | 200 OK |
| `/health/db` | 200 OK | 200 OK |

## 2026-12-01 — Borrado automático de ramas al fusionar un PR

El 1 de diciembre de 2026, hacia las 22:20 en Bogotá (03:20 UTC del 2 de diciembre), se activó en GitHub la opción del repositorio «Automatically delete head branches» (`delete_branch_on_merge`). Antes estaba desactivada. El cambio se hizo por la API de GitHub y se comprobó con una segunda consulta.

**Por qué:** cada PR de documentación dejaba una rama que había que borrar a mano, y anotar ese borrado en la bitácora abría otro PR con otra rama más.

**Qué cambia:**

- Al fusionar un PR, GitHub borra su rama al momento.
- Una rama borrada así se puede restaurar con «Restore branch» desde el propio PR.
- Las copias locales de las ramas no se borran solas; hay que quitarlas con `git branch -D` o `git fetch --prune`.

**Primera comprobación:** el [PR #59](https://github.com/miguelate908/aura--intelligence/pull/59) (`27606a8`), fusionado a las 03:21:20 UTC, fue el primero con la opción activa. Su rama, `docs/borrado-rama-evento`, desapareció de GitHub sin intervención y su copia local se borró a mano. Render lo desplegó en 46,5 s y quedó en `live`. A las 03:22:26 UTC, `/health` y `/health/db` respondían 200, `/inventory` sin sesión respondía 401 y HSTS seguía presente.

No queda ninguna rama sin fusionar, ni en GitHub ni en local.

## 2026-12-01 — Despliegue de `198f882`: evento al guardar existencias de inventario

El [PR #57](https://github.com/miguelate908/aura--intelligence/pull/57) se fusionó en `master` como `198f882` el 1 de diciembre de 2026 a las 22:05:22 en Bogotá (03:05:22 UTC del 2 de diciembre). Era lo pendiente del módulo de inventario:

- **Eventos:** guardar existencias registra `inventory.created` la primera vez e `inventory.updated` las siguientes, con `entity_type="inventory"` y el id de la fila de existencias.
- **Descripción:** en español, por ejemplo «Existencias de «Tornillo» en «Norte» registradas: 10 (mínimo 3)».
- **Todo o nada:** las existencias y el evento se confirman en un solo commit, así que un guardado fallido no deja ninguno de los dos.
- **Dónde se ve:** en el historial, en «Actividad reciente» del panel y en la actividad del asistente.

Pasan 50 pruebas, 2 de ellas nuevas: crear y actualizar dejan su evento y la otra empresa no lo ve, y un guardado rechazado (422 o 404) no deja evento. Con el router anterior, la prueba del evento falla.

Render lo desplegó automáticamente en 1 min 8 s y es el despliegue activo del servicio. Con ese despliegue ya activo, a las 22:07:12 en Bogotá (03:07:12 UTC) se hicieron estas peticiones a `www.edith-intelligence.com`:

| Método | Ruta | Estado HTTP | Respuesta |
|---|---|---|---|
| GET | `/health` | 200 | `{"status":"ok"}` |
| HEAD | `/health` | 200 | Vacío |
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` |
| HEAD | `/health/db` | 200 | Vacío |
| GET | `/inventory` sin sesión | 401 | `{"detail":"Autenticación requerida o token inválido"}` |
| POST | `/inventory` sin sesión | 401 | Rechazada sin guardar nada |

HSTS sigue presente (`max-age=15552000`).

**Sin probar:** que el evento aparezca al guardar existencias con una sesión real, ni contra PostgreSQL.

**Antes de este PR:** el registro del inventario (PR #56, `2d4689f`) quedó en `live` en 52,2 s, con `/health` y `/health/db` en 200 a las 02:45:27 UTC.

**Ramas:** se borraron, en GitHub y en local, `docs/despliegue-inventario` (PR #56) y `feat/evento-inventario` (PR #57), tras comprobar que coincidían con lo fusionado.

**Después de este registro:** el PR #58 (`8839ec2`), que añadía esta entrada, quedó en `live` en 58,4 s, con `/health` y `/health/db` en 200 y `/inventory` sin sesión en 401 a las 03:11:28 UTC. Después se borró también su rama, `docs/despliegue-evento-inventario`, en GitHub y en local, tras comprobar que coincidía con lo fusionado y no tenía PR abierto. No queda ninguna rama sin fusionar.

## 2026-12-01 — Despliegue de `49bcba6`: módulo de inventario en producción

El [PR #55](https://github.com/miguelate908/aura--intelligence/pull/55) se fusionó en `master` como `49bcba6` el 1 de diciembre de 2026 a las 21:18:32 en Bogotá (02:18:32 UTC del 2 de diciembre). Trae el módulo de inventario rescatado de la rama local `wip/inventario` (`6b8850a`, 30-11):

- el modelo `Inventory`, con existencias únicas por producto y bodega;
- `GET /inventory` y `POST /inventory`, solo con datos de la empresa de la sesión;
- la validación de `InventoryCreate`;
- la página `/app/inventory`, con su enlace en el menú.

Se descartaron los cambios obsoletos de esa rama en `main.py`, `Dockerfile`, Vite, `package.json`, `package-lock.json` y `backend/static/`. Pasan 48 pruebas, 4 de ellas nuevas de inventario.

Render lo desplegó automáticamente en 1 min 2 s y es el despliegue activo del servicio. El log no muestra errores y termina con «Application startup complete» y «Your service is live»: la tabla `inventory`, que crea `create_all`, no impidió el arranque.

Con ese despliegue ya activo, a las 21:20:30 en Bogotá (02:20:30 UTC) se hicieron estas peticiones a `www.edith-intelligence.com`:

| Método | Ruta | Estado HTTP | Respuesta |
|---|---|---|---|
| GET | `/health` | 200 | `{"status":"ok"}` |
| HEAD | `/health` | 200 | Vacío |
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` |
| HEAD | `/health/db` | 200 | Vacío |
| GET | `/inventory` sin sesión | 401 | `{"detail":"Autenticación requerida o token inválido"}` |
| GET | `/api/inventory` sin sesión | 401 | `{"detail":"Autenticación requerida o token inválido"}` |
| POST | `/inventory` sin sesión | 401 | Rechazada sin guardar nada |
| GET | `/app/inventory` | 200 | Página del sitio (`text/html`) |

HSTS sigue presente (`max-age=15552000`).

**Sin probar:** el uso con sesión (guardar existencias, la tabla, las tarjetas «Unidades en inventario» y «Con stock bajo» del panel) y el borrado en cascada de existencias al eliminar un producto o una bodega en PostgreSQL. Tampoco se registra todavía un evento en el historial al guardar existencias.

**Ramas:** se borraron `feat/inventario` (PR #55), en GitHub y en local, y `wip/inventario`, que era solo local; su router y su página están idénticos en `master`. Ya no queda ninguna rama sin fusionar.

## 2026-12-01 — Despliegue de `799e008`: resumen del panel en producción y limpieza de ramas

El [PR #52](https://github.com/miguelate908/aura--intelligence/pull/52) se fusionó en `master` como `799e008` el 1 de diciembre de 2026 a las 20:55:28 en Bogotá (01:55:28 UTC del 2 de diciembre). Trae `GET /summary/`, el commit del 27-11 de `claude/laughing-curie-oo3vhz` que nunca tuvo PR, aplicado sobre el `master` actual. Render lo desplegó automáticamente en 57,6 s y es el despliegue activo del servicio.

Con ese despliegue ya activo, a las 20:57:48 en Bogotá (01:57:48 UTC) se hicieron estas peticiones de solo lectura a `www.edith-intelligence.com`:

| Método | Ruta | Estado HTTP | Cuerpo de la respuesta |
|---|---|---|---|
| GET | `/health` | 200 | `{"status":"ok"}` |
| HEAD | `/health` | 200 | Vacío |
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` |
| HEAD | `/health/db` | 200 | Vacío |
| GET | `/summary/` sin sesión | 401 | `{"detail":"Autenticación requerida o token inválido"}` |
| GET | `/api/summary/` sin sesión | 401 | `{"detail":"Autenticación requerida o token inválido"}` |

`/summary/` está protegido igual que `/customers/`, y HSTS sigue presente (`max-age=15552000`). No se probó la respuesta con sesión (conteos y actividad reciente en el panel).

**Limpieza de ramas:** se borraron en GitHub las ramas de los PR fusionados hoy (#47 a #51) y dos ramas antiguas sin fusionar:

- `claude/laughing-curie-700g4h` (26-11): su revisión de calidad de datos ya había llegado con el PR #47.
- `claude/laughing-curie-oo3vhz` (27-11): su código llegó con el PR #52.

Después de fusionar este registro (PR #53, `f9cc594`, desplegado en `live` en 47,3 s, con `/health` y `/health/db` en 200 a las 02:04:02 UTC) se borraron también, en GitHub y en local, `feat/resumen-panel` (PR #52) y `docs/despliegue-resumen` (PR #53). Antes de borrar cada rama se comprobó que su punta coincidía con lo fusionado en su PR y que no tenía PR abierto.

Ya no queda ninguna rama sin fusionar en GitHub. Solo sigue `wip/inventario`, que es local e incompleta: su página llama a `/inventory`, que todavía no existe en el backend.

## 2026-12-01 — Despliegue de `6e115f2`: HSTS activo en producción

El [PR #50](https://github.com/miguelate908/aura--intelligence/pull/50) se fusionó en `master` como `6e115f2` el 1 de diciembre de 2026 a las 20:41:46 en Bogotá (01:41:46 UTC del 2 de diciembre). Render lo desplegó automáticamente en 55,4 s y es el despliegue activo del servicio.

Con ese despliegue ya activo, a las 20:43:04 en Bogotá (01:43:04 UTC) se hicieron estas peticiones de solo lectura a `www.edith-intelligence.com`:

| Método | Ruta | Estado HTTP | Cuerpo de la respuesta | `Strict-Transport-Security` |
|---|---|---|---|---|
| GET | `/health` | 200 | `{"status":"ok"}` | `max-age=15552000` |
| HEAD | `/health` | 200 | Vacío | `max-age=15552000` |
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` | `max-age=15552000` |
| HEAD | `/health/db` | 200 | Vacío | `max-age=15552000` |
| GET | `/` | 200 | Página del sitio | `max-age=15552000` |
| HEAD | `/` | 200 | Vacío | `max-age=15552000` |

`X-Content-Type-Options: nosniff` sigue presente.

**Hueco conocido:** `https://edith-intelligence.com/`, sin `www`, responde 301 hacia `www` sin HSTS, porque esa redirección la hace Render antes de llegar a la app. Solo queda sin proteger la primera visita escrita como `http://edith-intelligence.com`; al llegar a `www` el navegador recibe la cabecera. Cubrirlo exigiría `preload` o gestionar los DNS fuera de Wix, y por ahora no se recomienda.

## 2026-12-01 — HSTS en la app: el dominio no pasa por la cuenta de Cloudflare

La entrada de supervisión del 01-12 recomendaba activar HSTS en Cloudflare. Al intentarlo se comprobó que no es posible:

- La cuenta de Cloudflare no tiene ninguna zona.
- Los DNS de `edith-intelligence.com` están en Wix (`ns4.wixdns.net`, `ns5.wixdns.net`). `www` es un CNAME a `aura-intelligence-05q5.onrender.com` y el dominio raíz apunta a una IP de Render.
- El `Server: cloudflare` de las respuestas es la CDN que Render pone delante de sus servicios, sin acceso a su configuración.

Por eso la cabecera la envía ahora la propia app desde el middleware de `backend/main.py`: `Strict-Transport-Security: max-age=15552000` (6 meses), solo en peticiones HTTPS. No incluye `includeSubDomains` porque los subdominios de Wix no los controla esta app, ni `preload` porque salir de esa lista tarda meses. `X-Content-Type-Options: nosniff` ya se enviaba. Hay una prueba nueva en `backend/tests/test_app_startup.py` y pasan 42 pruebas.

## 2026-12-01 — Despliegue de `85fbdf4`: versiones fijas del backend en producción

El [PR #48](https://github.com/miguelate908/aura--intelligence/pull/48) se fusionó en `master` como `85fbdf4` el 1 de diciembre de 2026 a las 20:23:43 en Bogotá (01:23:43 UTC del 2 de diciembre). Render lo desplegó automáticamente: el build duró 46,9 s, el log termina con "Your service is live" y es el despliegue activo del servicio. [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc7n68e7bikc73fmamgg)

El log del build muestra que se instalaron exactamente las versiones fijadas en `backend/requirements.txt`: fastapi 0.165.0, uvicorn 0.55.0, sqlalchemy 2.0.58, psycopg2-binary 2.9.13, python-dotenv 1.2.4, pydantic 2.14.4, PyJWT 2.15.1, passlib 1.9.5 y bcrypt 4.0.1.

Con ese despliegue ya activo, a las 20:25:02 en Bogotá (01:25:02 UTC) se hicieron cuatro peticiones de solo lectura a `www.edith-intelligence.com`:

| Método | Ruta | Estado HTTP | Cuerpo de la respuesta |
|---|---|---|---|
| GET | `/health` | 200 | `{"status":"ok"}` |
| HEAD | `/health` | 200 | Vacío |
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` |
| HEAD | `/health/db` | 200 | Vacío |

La rama original `claude/laughing-curie-6r92ib` queda sustituida por el PR #48.

## 2026-12-01 — Despliegue de `09c6d6e` y verificación de salud en producción

Render completó el despliegue del commit `09c6d6e` de `master` ([PR #45](https://github.com/miguelate908/aura--intelligence/pull/45)) el 1 de diciembre de 2026 a las 17:59:58 en Bogotá (22:59:58 UTC). [Ver despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc7l2g4ipgvc73e8lp2g)

Tras el despliegue se hicieron cuatro peticiones de solo lectura a `www.edith-intelligence.com`. La base de datos estaba disponible durante la comprobación.

| Método | Ruta | Estado HTTP | Cuerpo de la respuesta |
|---|---|---|---|
| GET | `/health/db` | 200 | `{"status":"ok","database":"ok"}` |
| HEAD | `/health/db` | 200 | Vacío |
| GET | `/health` | 200 | `{"status":"ok"}` |
| HEAD | `/health` | 200 | Vacío |

## 2026-12-01 — Supervisión diaria y versiones fijas de dependencias

**Rama:** creada en `claude/laughing-curie-6r92ib` desde `master` (`39e5e67`) y llevada a `chore/fijar-versiones-backend` sobre el `master` actual. Con el `master` actual pasan 41 pruebas. El informe completo está en `docs/bitacora/2026-12-01.md`.

- **Supervisión:** pasan 38 pruebas. `pip-audit`, `pip check` y `npm audit` no encuentran problemas. Con PostgreSQL 16 local funcionan el registro, el login, la importación y el asistente, y se mantiene el aislamiento entre empresas. Producción y Render están en `39e5e67` y responden bien.
- **Hallazgo:** las 4 ramas del 26 al 29-11 llevan 6 días sin fusionar. Sin la del 26-11, el asistente de producción no hace la revisión de calidad de datos que usa la demo. Orden recomendado: 26 → 27 → 29 → 28.
- **Mejora:** `backend/requirements.txt` y `requirements-dev.txt` fijan con `==` las versiones auditadas hoy. Antes, cada build de Render instalaba la última versión publicada: FastAPI pasó de 0.162 a 0.165 desde el 25-11. Las 38 pruebas pasan y no hay vulnerabilidades conocidas.
- **Riesgo vigente:** producción sigue sin HSTS. Se recomienda activarlo en Cloudflare.
- **Comercial:** diciembre es el mes con más errores de cierre (Sovos Saphety). Una ferretería mediana maneja entre 500 y 2.000 referencias, que caben en una sola importación. Clientes: ninguno. Ingresos: COP 0.

## 2026-11-30 — CORE-002: registro y acceso con contenedores reales

Se verificó el commit `02bdefb` del [PR #43](https://github.com/miguelate908/aura--intelligence/pull/43) en un ejecutor temporal de GitHub Actions. Se levantaron la API y PostgreSQL 16 con `docker-compose.prod.yml`, una base nueva y datos ficticios. Se omitió `REGISTRATION_ENABLED` para probar el valor predeterminado.

| Petición HTTP | Resultado observado |
|---|---|
| `GET /auth/config` | HTTP 200 con `registration_enabled: false`. |
| `POST /auth/register` con datos válidos de una cuenta nueva | HTTP 403. El registro público quedó cerrado. |
| `POST /auth/login` con una cuenta creada previamente mediante `scripts/create_client.py` | HTTP 200. La API devolvió un token de acceso Bearer. |

Las peticiones se hicieron dentro del entorno temporal, sin publicar puertos ni acceder a producción. Al finalizar se eliminaron los contenedores, el volumen de PostgreSQL, la red, la imagen de la aplicación y la rama temporal. [Ver ejecución y resultados HTTP](https://github.com/miguelate908/aura--intelligence/actions/runs/46536727473)

## 2026-11-30 — Supervisión diaria, eventos en español y CSV de demostración

**Rama:** `claude/laughing-curie-anj1k6`, desde `master` (`bcd5afa`). Sin fusionar. Informe completo: `docs/bitacora/2026-11-30.md`.

- **Supervisión:** 38 pruebas pasan (34 + 4 nuevas), `pip-audit` y `npm audit` limpios, PostgreSQL 16 local correcto y aislamiento entre empresas verificado; producción y Render en `bcd5afa`, sanos.
- **Hallazgo:** hay 4 ramas diarias sin fusionar (26, 27, 28 y 29-11). Se probaron juntas en una copia temporal: solo hay conflictos triviales (este log y un comentario de `main.py`), y pasan 39 pruebas, que suben a 43 con la mejora de hoy. Orden recomendado: 26 → 27 → 29 → 28.
- **Mejora:** las descripciones de eventos de alta, edición y borrado pasan al español con concordancia de género («Bodega «Norte» creada»). `event_type` no cambia. Los eventos que ya existen en producción no se tocaron.
- **Demo:** `docs/comercial/plantillas/demo/` contiene CSV ficticios con errores típicos, verificados con la importación y con la revisión de calidad.
- **Riesgo nuevo:** producción no envía HSTS. Se recomienda activarlo en Cloudflare.
- **Comercial:** nuevos competidores identificados: Loggro (ERP con IA) y Odoo. Emprendimiento Digital 2026 exige al menos COP 1.000.000 en ventas: EDITH todavía no cumple ese requisito. Clientes: ninguno. Ingresos: COP 0.

## 2026-11-29 — Supervisión diaria y `/health/db`

**Rama:** `claude/laughing-curie-tgfwki` (sin fusionar). Informe completo: `docs/bitacora/2026-11-29.md`.

- Backend: 35 tests pasan; `pip-audit` y `npm audit` sin vulnerabilidades; el frontend compila. La app funciona contra PostgreSQL 16 local (login, altas, importación, asistente). Producción responde 200 en `/` y `/health`.
- Mejora: `GET|HEAD /health/db` devuelve 503 si PostgreSQL no responde, para un monitor externo. `/health` (el de Render) no cambia y no consulta la base. `HEAD /` ya no da 405.
- Sigue pendiente de tu aprobación fijar versiones en `backend/requirements.txt`.
- Acción comercial propuesta (no enviada): mensaje a contadores sobre el cierre de inventario de diciembre, ofreciendo el Piloto al precio vigente.

## 2026-11-28 — Supervisión diaria y `HEAD` para monitores de disponibilidad

**Rama:** `claude/laughing-curie-fkccjx`, desde `master` (`bcd5afa`, PR #38). No está fusionada.

### A. Supervisión

| Comprobación | Resultado |
|---|---|
| `pytest` del backend (Python 3.11, entorno limpio desde `requirements-dev.txt`) | 34 passed antes del cambio; 35 passed después |
| `pip-audit -r backend/requirements-dev.txt` / `pip check` | sin vulnerabilidades / sin conflictos |
| `npm ci` + `npm run build` en `frontend/` (Node 22) | `tsc` y `vite build` sin errores, 59 módulos |
| `npm audit` | 0 vulnerabilidades |
| PostgreSQL 16 local | la app crea las 9 tablas, `seed_demo.py` carga la empresa demo, login, `/customers/`, `/products/`, `/warehouses/` y `/assistant/chat` responden 200; sin token, 401 |
| Producción `www.edith-intelligence.com` | `/`, `/health`, `/login`, `/auth/config` responden 200 (0,2–0,5 s) |
| Render (API, solo lectura) | despliegue activo `bcd5afa` (PR #38), estado `live` desde el 26-11 01:24 UTC |

- `httpx2` en `requirements-dev.txt` se revisó por si era un paquete suplantado: es el que importa la `TestClient` de Starlette 1.10 (`import httpx2 as httpx`) y lo publica el mismo autor de Starlette. Sin riesgo.
- `npm outdated` muestra versiones mayores nuevas (React 19, Vite 8, TypeScript 7, plugin-react 6). No hay avisos de seguridad; no se actualizan sin un plan, porque son cambios mayores.
- La FastAPI de `backend/.runtime-deps` (pendiente del 25-11) sigue sin decidir; esa carpeta no está en este clon.

### B. Mejora del día: `HEAD` en `/`, `/health` y las rutas del sitio

- **Objetivo:** poder vigilar `www.edith-intelligence.com` con un monitor externo gratuito que avise si el sitio cae, antes de que lo note un cliente piloto.
- **Justificación:** el 25-11 se observó que `HEAD /` respondía `405 Method Not Allowed`; hoy producción sigue igual. Muchos monitores (UptimeRobot, entre otros) usan `HEAD` por defecto y marcarían el sitio como caído aunque funcione.
- **Cambio:** `backend/main.py` registra `/`, `/health`, `/app`, `/app/...`, `/privacidad` y `/login` con `GET` y `HEAD`. No se abre ningún endpoint nuevo ni cambia la autenticación: `HEAD /customers/` sigue en 405.
- **Prueba:** `test_head_requests_for_uptime_monitors` en `backend/tests/test_app_startup.py`.
- **Criterio de aceptación:** `HEAD` en esas rutas responde 200 sin cuerpo y con las cabeceras de seguridad; `GET` no cambia; las 35 pruebas pasan. Verificado también con uvicorn y PostgreSQL local.
- **Después de fusionar (tú decides):** crear un monitor gratuito sobre `https://www.edith-intelligence.com/health`. No se creó ninguna cuenta.

### C. Investigación comercial (prospectos, no clientes)

- **Ferreterías y distribuidores ferreteros:** el Gran Salón Ferretero de Bogotá reúne fabricantes, importadores, mayoristas y distribuidores, y su programa trata surtido, digitalización y logística ([Portafolio](https://www.portafolio.co/negocios/industrias/gran-salon-ferretero-llega-a-bogota-la-industria-que-mueve-mas-de-18-billones-busca-nuevos-mercados-505623)). Encaja con el ICP: miles de referencias y varias bodegas. No se encontró la fecha de 2027; confirmarla con el organizador.
- **Posible alianza:** Bogotá dio mentorías gratuitas en analítica de datos a 272 mipymes ([Portafolio](https://www.portafolio.co/economia/bogota-impulsa-la-productividad-de-272-mipymes-con-mentorias-gratuitas-en-analitica-de-datos-empresarial-492582)). Vale la pena averiguar si hay una nueva convocatoria y si admite proveedores o mentores externos. No se contactó a nadie.
- **Contexto:** las mipymes priorizan sostener el negocio y ganar productividad sin ampliar la nómina ([Portafolio](https://www.portafolio.co/negocios/empresas/las-mipymes-pisan-el-freno-y-cambian-de-objetivo-hoy-la-prioridad-es-sostener-el-negocio-no-crecer-498290), [Portafolio](https://www.portafolio.co/economia/empleo/productividad-antes-que-contratacion-siete-estrategias-para-que-las-pymes-ganen-eficiencia-sin-ampliar-su-nomina-497113)). Esto refuerza el mensaje de horas ahorradas frente a un auxiliar que consolida Excel (`PLAN-COMERCIAL.md` §4.1).
- No se encontró una encuesta de 2026 que mida el uso de Excel para inventario en pymes colombianas; no se cita ninguna cifra.

### D. Acción comercial propuesta para hoy

Hacer una lista de 10 distribuidores ferreteros de Bogotá o Medellín con datos públicos (sitio web, directorio de la Cámara de Comercio o lista de expositores del Gran Salón Ferretero) en `plantillas/registro-oportunidades.xlsx`, con la etapa «Prospecto». Después, enviarles el mensaje de primer contacto de `KIT-VENTAS.md`, adaptado a ferretería: *«¿Cuántos archivos de Excel usan hoy para saber qué referencia hay en cada bodega?»*. El envío lo haces tú.

### E. Marketing (borrador, sin publicar)

Publicación para LinkedIn: *«Muchas ferreterías y distribuidoras llevan miles de referencias en un Excel por bodega. Cuando alguien pregunta "¿dónde está este producto y quién lo compra?", la respuesta depende de una persona. En EDITH cargamos esos archivos por ti y en 30 días tienes clientes, productos y bodegas en un solo lugar, conectados. Tu Siigo o Alegra sigue llevando la contabilidad.»*

### F. Finanzas

Hoy no hubo gastos ni ingresos. La infraestructura estimada sigue en unos USD 13 al mes en Render (`docs/DESPLIEGUE.md`; confirma el valor en tu factura). Ingresos recibidos registrados: ninguno.

## 2026-11-27 — Supervisión diaria y resumen del panel en una sola petición

**Rama:** creada en `claude/laughing-curie-oo3vhz` desde `master` (`bcd5afa`, PR #38) y llevada el 01-12 a `feat/resumen-panel` sobre el `master` actual. No se envió ni se publicó nada.

### A. Supervisión técnica

| Comprobación | Resultado |
|---|---|
| `pytest` del backend (antes del cambio) | 34 passed |
| `pytest` del backend (después del cambio) | 36 passed (2 pruebas nuevas) |
| `pip-audit -r backend/requirements.txt` y `pip check` | Sin vulnerabilidades conocidas; sin dependencias rotas |
| `npm ci`, `tsc` y `vite build` en `frontend/` | Compila sin errores (59 módulos) |
| `npm audit` | 0 vulnerabilidades |
| PostgreSQL 16 local | El servidor arranca, crea las 9 tablas; registro, inicio de sesión, alta de cliente, producto y bodega, y `/summary/` funcionan |
| Producción `https://www.edith-intelligence.com` (15:08 UTC) | `/health`, `/`, `/login` y `/auth/config` responden 200; sirve `index-BDntQdFc.js`, el mismo bundle que compila `master` |

**Matiz sobre PostgreSQL.** Las pruebas de `pytest` fijan `DATABASE_URL=sqlite://` dentro de cada archivo, así que **nunca prueban PostgreSQL**, aunque se ejecuten con otra variable. La verificación con PostgreSQL de hoy fue manual, con el servidor en marcha. Desde esta sesión no hay acceso a la base de producción.

**Observaciones (sin cambios hechos):**
- El panel pide `GET /inventory`, que no existe (`main.py` indica que `routers.inventory` está pendiente). Responde 404 y las tarjetas de inventario quedan ocultas. No afecta al usuario, pero genera un 404 en cada visita al Resumen.
- Las descripciones de los eventos están en inglés («Customer 'X' created») en un producto en español. Se ven ahora en «Actividad reciente». Propuesta para otro día: traducirlas por `event_type`.
- `GET /events/` ordena solo por `created_at`; los eventos del mismo segundo pueden salir en cualquier orden. `/summary/` desempata por `id`.

### B. Mejora del día: resumen del panel con conteos en la base

- **Objetivo.** El Resumen del panel debe cargar con una sola petición y mostrar qué pasó últimamente en la empresa.
- **Justificación.** Antes el panel descargaba **todas** las filas de clientes, productos, bodegas y eventos solo para contarlas (4 peticiones). La tabla de eventos crece con cada alta, edición o borrado, así que el Resumen se volvía más lento con el uso, justo en los clientes que más usan el producto. Además, no mostraba actividad: un cliente no veía que su equipo estaba trabajando.
- **Cambio.**
  - `backend/routers/summary.py` (nuevo): `GET /summary/` devuelve los conteos con `COUNT` filtrados por la empresa de la sesión y los 5 eventos más recientes. Exige sesión.
  - `backend/main.py`: registra el router (2 líneas).
  - `frontend/src/pages/Dashboard.tsx`: usa `/summary/` y añade la tarjeta «Actividad reciente».
  - `backend/tests/test_summary.py` (nuevo): aislamiento entre empresas, conteos, límite de 5 eventos, orden y 401 sin sesión. No modifica `test_auth_tenant_isolation.py` (lo usa la CI de seguridad).
- **Criterio de aceptación (cumplido).** Al abrir `/app`, el navegador hace una petición a `/summary/` en lugar de cuatro listas completas; los números coinciden con los registros de la empresa y no incluyen los de otra; sin sesión, 401. Comprobado con `pytest` y con Playwright sobre PostgreSQL.

### C–E. Comercial, monetización y marketing

**Acción comercial del día (para que la apruebes y la hagas tú).** Usar «Actividad reciente» en el guion de demostración (`KIT-VENTAS.md` §3): tras cargar los datos del prospecto, volver al Resumen y mostrar que cada cambio queda registrado con fecha y hora. Responde a la pregunta del dueño de pyme «¿qué hizo mi equipo hoy?», que Siigo y Alegra no responden en su pantalla de inicio. Es coherente con el posicionamiento como complemento (§3.1 del plan) y no promete nada que no exista.

**Idea de publicación para LinkedIn (borrador, sin publicar):** «¿Sabes qué cambió hoy en tu inventario y en tu cartera de clientes sin preguntarle a nadie? En EDITH Intelligence, el resumen muestra la actividad reciente de tu equipo. Si usas Siigo o Alegra para contabilidad, EDITH ordena el resto de tu operación.»

**Clientes confirmados:** ninguno. **Ingresos registrados:** COP 0. No se contactó a ninguna empresa.

### F. Control financiero

Sin gastos nuevos: no se contrató, compró ni suscribió nada. Los costos conocidos siguen siendo los de `render.yaml` (servicio web `starter` y base `basic-256mb`) y el dominio. Desde esta sesión no hay acceso a la facturación de Render ni del dominio, así que no se pueden confirmar importes.

## 2026-11-26 — Supervisión diaria y revisión de calidad de datos en el asistente

**Rama:** `claude/laughing-curie-700g4h` (desde `master` en `bcd5afa`). La mejora del asistente y sus pruebas se fusionaron en `master` mediante el [PR #47](https://github.com/miguelate908/aura--intelligence/pull/47).

### A. Supervisión técnica

| Comprobación | Resultado |
|---|---|
| `master` frente a la rama | Sin diferencias al empezar; árbol limpio |
| `pytest` del backend (SQLite) | 35 passed (34 previas + 1 nueva) |
| Pruebas del workflow de CI (`test_jwt_tokens.py`, `test_auth_tenant_isolation.py`) | 19 passed |
| PostgreSQL 16 local | Conecta; `create_all` crea las 9 tablas; registro, login, alta de cliente y producto, `/query/company/{id}` y `/assistant/chat` responden bien; sin errores en el log de uvicorn |
| `npm ci` + `npm run build` | Compila (`tsc` sin errores, Vite 6.4.6) |
| `npm audit` | 0 vulnerabilidades |
| `pip-audit -r requirements.txt` / `pip check` | Sin vulnerabilidades conocidas / sin dependencias rotas |

La prueba con PostgreSQL usó una base temporal del contenedor de la sesión, no la de Render. Desde esta sesión no hay acceso a la base de producción.

**Riesgo corregido en las pruebas.** El límite de registro (5 por IP y hora) es global al proceso. Las pruebas de `test_auth_tenant_isolation.py` ya registraban casi 5 cuentas, así que cualquier prueba nueva que registrara usuarios fallaba con 429. `setup_function` ahora vacía los limitadores de registro y login antes de cada prueba. Solo cambia el código de prueba; el limitador de producción no se tocó.

### B. Mejora del producto: «Revisa la calidad de mis datos»

- **Objetivo:** que el cliente vea en un mensaje qué datos tiene incompletos o duplicados después de importar su Excel/CSV.
- **Justificación:** el Piloto (`PLAN-COMERCIAL.md` §4) promete un «informe de hallazgos sobre la calidad y organización de los datos». Hasta hoy ese informe se tenía que armar a mano. Ahora el panel da una primera versión, y el cliente la puede repetir solo después de corregir.
- **Cambio:** nueva intención `quality` en `backend/routers/assistant.py`. Se activa con «calidad», «duplicados», «repetidos», «incompletos» o «revisa mis datos». Revisa, solo dentro de la empresa del token:
  - clientes sin correo ni teléfono;
  - correos de cliente repetidos (sin distinguir mayúsculas ni espacios);
  - nombres de cliente repetidos;
  - productos con precio 0 o sin precio;
  - SKU repetidos.
  Muestra hasta 5 duplicados por tipo. La ayuda del asistente incluye el nuevo ejemplo.
- **Criterio de aceptación:** con 3 clientes (dos con el mismo correo en distinto formato y uno sin contacto) y 2 productos (SKU repetido, uno con precio 0), la respuesta lista los cinco hallazgos; otra empresa recibe «Todavía no hay datos que revisar» y no ve nada de la primera. Lo comprueba `test_assistant_data_quality_flags_issues_only_for_own_company`, y se verificó a mano contra PostgreSQL.
- No se cambiaron el modelo de datos, las migraciones ni el frontend.

### C–E. Comercial, monetización y marketing

- **Acción comercial del día (propuesta, no ejecutada):** usar la revisión de calidad como gancho de la demo. En la llamada, importar un CSV de muestra con errores típicos (clientes repetidos, SKU duplicados, precios en 0) y pedir «Revisa la calidad de mis datos». Así el prospecto ve en 1 minuto el problema que el Piloto resuelve. Encaja con el ICP primario (distribución y logística), que maneja listas de clientes y catálogos en Excel.
- **Mensaje sugerido para LinkedIn (borrador, no publicado):** «¿Cuántos clientes repetidos tiene tu Excel? En la mayoría de pymes que trabajan con hojas de cálculo aparecen correos duplicados, productos sin precio y clientes sin forma de contacto. EDITH Intelligence lo revisa en segundos después de importar tus datos. Si quieres verlo con una muestra de tus datos, escríbeme.» No incluye cifras de mercado porque no hay una fuente verificada.
- No se contactó a nadie ni se publicó nada. No hay clientes confirmados ni ingresos nuevos que registrar.

### F. Finanzas

Sin gastos nuevos en esta sesión: no se compró ni contrató nada. Los costos de Render (plan `starter` y base `basic-256mb`, según `render.yaml`) siguen como estaban.

### Pendientes registrados el 26 de noviembre

- Revisar y fusionar la mejora del asistente (completado en el PR #47).
- Preparar el CSV de muestra para la demo con datos ficticios. No uses datos reales de clientes.

## 2026-11-25 — Verificación en producción del aviso «Pedir autorización» (PR #38)

Render registró como exitoso el despliegue del commit `bcd5afa` a las 20:24:06 de Bogotá (26 de noviembre a la 01:24:06 UTC). El corte que aplica el panel corresponde a la publicación anterior de la política de privacidad, el **25 de noviembre a las 21:47:36 UTC** (`2026-11-25T21:47:36Z`). [PR #38](https://github.com/miguelate908/aura--intelligence/pull/38) · [Despliegue en Render](https://dashboard.render.com/web/srv-dc0t08jl550s73bge5eg/deploys/dep-dc3ok1d9el5s73aindk0)

Dos sesiones aisladas de Edge cargaron el HTML y los archivos JavaScript y CSS públicos de `www.edith-intelligence.com/app/requests`. En ambos navegadores se interceptaron las consultas de solicitudes y permisos antes de llegar al servidor. Se usaron exclusivamente solicitudes simuladas, sin iniciar sesión con una cuenta real, consultar datos personales ni modificar producción.

| Instante probado | Bogotá (25 nov.) | Tokio (26 nov.) | Marca observada en ambas zonas |
|---|---|---|---|
| Un segundo antes | 16:47:35 | 06:47:35 | Pedir autorización |
| Corte exacto | 16:47:36 | 06:47:36 | Sin marca |
| Un segundo después | 16:47:37 | 06:47:37 | Sin marca |

**Pasaron seis casos en Bogotá y los mismos seis en Tokio.** Además de los tres de la tabla, `2026-11-25T16:47:35.999-05:00` mostró «Pedir autorización», `2026-11-26T06:47:36+09:00` quedó sin marca y la fecha sin zona `2026-11-25T21:47:35` mostró «Revisar autorización». La ausencia de marca indica únicamente que la solicitud no es anterior al corte.

## 2026-11-25 — Limpieza de python-jose en el `.venv` local y en `backend/.runtime-deps`

Seguimiento de CORE-001 en la copia de trabajo principal. Estos cambios son locales y no pasan por git: `.venv` y `backend/.runtime-deps` están ignorados.

**`.venv` principal.** python-jose y ecdsa ya no estaban instalados. Quedaban `rsa` 4.9.1, `pyasn1` 0.6.5 y `six` 1.17.0, que solo había instalado python-jose: ningún paquete los requería y ningún archivo del backend los importaba. Se desinstalaron. Se guardó antes un `pip freeze` por si hacía falta reinstalar algo.

**`backend/.runtime-deps`** (paquetes copiados fuera del `.venv`; ningún script la usa; después se eliminó entera, ver abajo):
- Se eliminó `jose/` (30 archivos de python-jose 3.5.0).
- Se eliminaron los restos de la misma instalación: `ecdsa` 0.19.2 (PYSEC-2026-1325), `python_jose-3.5.0.dist-info`, `rsa`, `pyasn1`, `six.py`, sus `.dist-info` y los 6 ejecutables `bin/pyrsa-*.exe`. Antes se comprobó que ningún otro paquete de la carpeta los importaba.
- `pip-audit --path` encontró `opentelemetry-api` 1.45.1 (CVE-2026-126360). FastAPI 0.162.0 lo requiere de forma obligatoria, así que se actualizó a 1.45.2 con `--no-deps`; su única dependencia, `typing-extensions`, ya estaba. Se quitó el `.dist-info` de 1.45.1 que pip deja al instalar con `--target`.
- Se quitó `sqlalchemy-2.1.6.dist-info`. El código instalado es 2.0.51, y ninguno de los archivos exclusivos de 2.1.6 existía en disco: eran metadatos sobrantes que hacían creer que había SQLAlchemy 2.1.6.

**Verificación**

| Comprobación | Resultado |
|---|---|
| `pip-audit` en el `.venv` principal | No known vulnerabilities found |
| `pip check` en el `.venv` principal | No broken requirements found |
| `pip-audit --path backend/.runtime-deps` | No known vulnerabilities found |
| `pytest` del backend con el `.venv` principal | 5 passed |
| jose, ecdsa, rsa, pyasn1, six en el `.venv` | no se encuentran |

**Carpeta eliminada.** La FastAPI de `backend/.runtime-deps` no se podía cargar: sus binarios, como `_pydantic_core.cp312-win_amd64.pyd`, eran para Python 3.12 y el equipo solo tiene 3.11. Por decisión del usuario, el mismo 2026-11-25 se eliminó la carpeta completa (84 MB, 3.476 archivos). Antes se comprobó que solo contenía paquetes de terceros reinstalables y que ningún script, configuración, Dockerfile ni el `.venv` la referenciaba. Después, las 5 pruebas del backend pasaron con el `.venv` principal y `pip-audit` no encontró vulnerabilidades. Se mantiene `.runtime-deps/` en `backend/.gitignore` para que no se suba por error si se vuelve a crear.

## 2026-11-25 — Bitácoras antiguas archivadas en `docs/bitacora/`

Tres ramas sin fusionar tenían el código ya en `master`, pero guardaban informes de supervisión que no estaban en `master`. Antes de borrarlas, con la autorización del usuario, esos informes se copiaron sin cambios a `docs/bitacora/`:

- `2026-11-21.md`, de `claude/ecstatic-wright-gdujta`;
- `2026-11-24.md`, de `claude/laughing-curie-leps3u`;
- `2026-11-25-supervision.md`, de `claude/laughing-curie-m34ua3`. Es el informe que detectó el riesgo de `backend/static`.

`docs/bitacora/README.md` indica la rama y el commit de origen de cada uno. Las ramas se borran después de fusionar este cambio.

## 2026-11-25 — Correo de autorización para solicitudes anteriores

**Rama:** `claude/determined-hamilton-ljygsk`, recreada desde `master`. No está fusionada. No se envió ningún correo.

**Cambio:** `docs/comercial/KIT-VENTAS.md` §9 (nuevo) incluye el correo para quienes enviaron el formulario de demo antes de que se actualizara la política de privacidad. Esas personas aceptaron la política anterior, que preveía el borrado a los 7 días.

El correo hace dos cosas:

- Responde a su solicitud de demostración.
- Pide una autorización explícita («Sí, autorizo») para conservar sus datos en el registro de seguimiento comercial hasta 12 meses después del último contacto.

**Reglas del procedimiento:**

- Se envía un solo correo, sin insistir.
- Si la persona no responde, sus datos no se copian al registro.
- Cada autorización se anota en «Notas» del registro y su respuesta se guarda como prueba (Ley 1581).
- El correo de notificación se usa solo para atender la solicitud original.

**Pendiente de tu parte:**

- Completar los corchetes.
- Comprobar que la política nueva ya esté publicada.
- Hacer revisar el correo junto con la política.
- Enviarlo tú: Claude no envía correos.

## 2026-11-25 — Logs de Render: el build compila el frontend en cada despliegue

**Alcance.** Revisión con la API de Render (clave de solo lectura del usuario) del servicio `aura-intelligence` (`srv-dc0t08jl550s73bge5eg`, rama `master`, despliegue automático activado), hecha entre las 21:58 y las 22:01 UTC. Responde a lo que quedó **no verificado** en la entrada «Verificación externa de producción tras el PR #24».

**Despliegues.** Los nueve más recientes, de `208a587` (#25) a `f100ec8` (#33), terminaron bien. Ninguno tiene estado `build_failed`. El activo a las 22:01 UTC es `f100ec8` (#33), en vivo desde las 22:00:55.

| Commit | PR | Vite | Bundle compilado | `npm ci` |
|---|---|---|---|---|
| `09ed1ce` | #24 | 5.4.21 | `index-xmmbltQo.js` y `index-D6PzXnmm.css` | 4 vulnerabilidades (3 moderadas, 1 alta) |
| `05bf16f` | #26 | 6.4.6 | `index-G1M1fVdK.js` y `index-BsvzXWJM.css` | 0 vulnerabilidades |
| `935d9ff` | #30 | 6.4.6 | `index-wBjVE1yG.js` y `index-BsvzXWJM.css` | 0 vulnerabilidades |
| `f100ec8` | #33 | 6.4.6 | `index-wBjVE1yG.js` y `index-BsvzXWJM.css` (sin cambios en `frontend/`) | 0 vulnerabilidades |

**Log del build** (`935d9ff` y `f100ec8`, el mismo resultado):
- Render ejecuta el `buildCommand` de `render.yaml`. `node --version` imprime `v22.22.0` (desde `NODE_VERSION`) y `npm --version`, `10.9.4`. **El runtime Python de Render sí dispone de Node**, que era lo que la documentación de Render no confirmaba.
- `tsc --noEmit` y `vite build` terminan sin errores (59 módulos). Después, `pip install -r backend/requirements.txt` instala Python 3.11.9.
- Cada build dura alrededor de un minuto. Lo siguen `Build successful`, el arranque de `uvicorn` con `Application startup complete` y `Your service is live` en `https://www.edith-intelligence.com`.

**Producción** (22:01 UTC): `/` carga `index-wBjVE1yG.js`; `/health`, `/login` y `/auth/config` responden 200. El bundle de #24 (`index-xmmbltQo.js`) devuelve 404. Dejó de servirse con el despliegue de #26, que pasó a Vite 6 (ver «Despliegue en Render con Vite 6 y React Router 7 (PR #26)»); #30 cambió `frontend/src` y generó el bundle actual. Es lo esperado: Render compila en cada despliegue y no guarda bundles anteriores. Por eso la verificación de las 21:32 UTC (activo `d76d43a`, bundle `xmmbltQo`) era correcta en su momento.

**Observación menor.** Durante el arranque, una petición `HEAD /` desde `127.0.0.1` recibió `405 Method Not Allowed`. Render da el servicio por activo mediante `GET /health`, que responde 200, así que no afecta al despliegue. Solo importaría para un monitor externo que comprobara la disponibilidad con `HEAD /`.

## 2026-11-25 — Marca única: EDITH Intelligence

**Decisión del usuario (25-11-2026):** la marca comercial es **EDITH Intelligence**. El sitio, el panel y el dominio (`www.edith-intelligence.com`) ya la usaban. Faltaban los documentos comerciales.

**Cambio.** Se rehízo sobre el `master` actual el commit `0be0a9a` de la rama `claude/laughing-curie-leps3u`, que estaba construida sobre un `master` antiguo.
- `docs/comercial/KIT-VENTAS.md` (36 menciones) y `PLAN-COMERCIAL.md` (14): «AURA» pasa a «EDITH», también en los mensajes, la propuesta de piloto y el borrador del acuerdo de referidos. Incluye las secciones añadidas después de esa rama: posicionamiento frente a Siigo y Alegra, y acuerdo de referidos.
- `docs/DESPLIEGUE.md`: el ejemplo `create_client.py --company` usa «EDITH Intelligence».
- `KIT-VENTAS.md`: la respuesta a la objeción «¿Y si después me quiero ir?» ya no dice que falta la exportación. **Exportar CSV** existe en el panel desde el PR #21.

**Se mantienen a propósito** los identificadores técnicos con «aura»:
- servicio `aura-intelligence` y base `aura-db` en `render.yaml`: si se renombran, Render crea recursos nuevos y vacíos;
- nombre del repositorio;
- clave `aura_token` del navegador: si se cambia, se cierra la sesión de todos los usuarios;
- logger `aura.contact`;
- correo de ejemplo `demo@aura.local`.

Ningún cliente ve estos identificadores.

**Plantilla `docs/comercial/plantillas/registro-oportunidades.xlsx`.** Se actualizó después de que se fusionara el PR #30, que modificaba el mismo archivo. Se editaron directamente los XML internos, sin regenerar el libro. Cambian el título de «Leyenda», el texto sobre referidos de contadores y el autor de los comentarios de cuatro celdas, que pasa de «AURA» a «EDITH». Al comparar con openpyxl, solo difieren esas 2 celdas y esos autores. Las 2.325 fórmulas, las 8 validaciones y el formato condicional siguen iguales. LibreOffice recalculó el libro sin errores.
## 2026-11-25 — Despliegue en Render con Vite 6 y React Router 7 (PR #26)

El PR #26 se fusionó en `master` (`05bf16f`): `vite ^6.4.6`, `@vitejs/plugin-react ^5.2.0`, `react-router-dom ^7.18.7`, `node:22-alpine` en el `Dockerfile` y `backend/static` en `.dockerignore`. Con esto, `npm audit` en `frontend/` reporta 0 vulnerabilidades. La rama `claude/magical-cerf-238ltt` se borró después de la fusión.

El responsable confirmó que el despliegue automático en Render de esa fusión salió bien. Queda cerrado el pendiente de la entrada «Actualización de dependencias del frontend»: el build de Render con Node 22.22.0 compila el sitio con Vite 6 y producción lo sirve. La confirmación es del responsable; desde esta sesión no hay acceso a Render.

## 2026-11-25 — `pytest` funciona sin `python -m`

`pytest -q` desde `backend/` fallaba al recoger las pruebas (`No module named 'database'`), porque el ejecutable `pytest` no añade la carpeta actual a la ruta de importación. Con `python -m pytest` sí funcionaba, y así lo ejecuta el CI.

Nuevo `backend/pytest.ini` con `pythonpath = .` y `testpaths = tests`. Con pytest 9.2.0 y Python 3.11: `pytest -q` desde `backend/`, `python -m pytest -q` y `pytest -q backend` desde la raíz → 34 passed en los tres casos. El CI no cambia.

## 2026-11-25 — Política de privacidad: conservación del registro de oportunidades

**Rama:** `claude/determined-hamilton-ljygsk`, recreada desde `master`. No está fusionada.

**Plazos que decidiste:**

- Las oportunidades que no son cliente se conservan hasta 12 meses después del último contacto.
- Los datos de clientes se conservan mientras dure la relación comercial. Al terminar, solo se guarda lo que exija la ley contable o tributaria.

**Cambios:**

- `frontend/src/pages/Privacy.tsx`:
  - La finalidad incluye el seguimiento comercial de la solicitud.
  - Si el prospecto llegó por un contador, a ese contador solo se le informa si contrató y cuánto pagó, para calcular su comisión.
  - La sección Conservación explica que la plataforma sigue borrando a los 7 días y que las solicitudes calificadas se copian a un registro privado, con los plazos anteriores.
  - Una solicitud de eliminación también borra los datos del registro, aunque no se haya cumplido el plazo.
- `frontend/src/pages/Requests.tsx`: el aviso del panel dice que hay que copiar las solicitudes calificadas antes de los 7 días.
- `docs/comercial/plantillas/registro-oportunidades.xlsx`:
  - Nueva columna «Fecha del último contacto».
  - Nuevo parámetro de 12 meses en «Listas».
  - Nueva alerta «Borrar: 12 meses sin actividad», que no se aplica a clientes.
  - Nuevo conteo en «Resumen» y Leyenda actualizada.
- `KIT-VENTAS.md` §7 y `PLAN-COMERCIAL.md` §7: reflejan los nuevos plazos.

**Sin cambios:** el borrado automático a los 7 días en el backend (`DEMO_RETENTION_DAYS = 7`) y el texto de consentimiento del formulario, que remite a la política.

**Verificación:**

- `npm run build` (tsc y vite) compila sin errores.
- LibreOffice recalculó la plantilla sin errores.
- Prueba en una copia aparte, ya borrada:
  - un perdido sin actividad desde 10-2025 muestra «Borrar: 12 meses sin actividad»;
  - un cliente con el último contacto en 01-2025 no muestra alerta;
  - un prospecto activo no muestra alerta;
  - el resumen cuenta 1 registro por borrar.

**Pendiente de tu parte:**

- Que un profesional revise la política; sigue marcada como borrador.
- El consentimiento de quien envió el formulario antes de este cambio se dio con la política anterior, que preveía el borrado a los 7 días. No copies esas solicitudes al registro sin pedirles autorización.
- La política se publica al desplegar `master` en Render.

## 2026-11-25 — Verificación externa de producción tras el PR #24

**Alcance.** Comprobación desde fuera de `https://www.edith-intelligence.com`, hecha entre las 21:30 y las 21:32 UTC, sin acceso a Render. El log del despliegue no se revisó, porque no había clave de API ni conector de Render en la sesión. `https://edith-intelligence.com` redirige a `www`.

| Comprobación | Resultado |
|---|---|
| `GET /` | 200; `index.html` carga `assets/index-xmmbltQo.js` y `assets/index-D6PzXnmm.css` |
| `GET /health` | 200, `{"status":"ok"}` |
| `GET /login`, `GET /auth/config` | 200 |
| `GET /static/assets/index-xmmbltQo.js` | 200; SHA-256 `d4122cef07f2b6fd247379c92b26e589b3feaed4ac49f8fbdac7d88113db968d`, igual al compilado en el PR #24 con Node 22 y en la etapa `web` de Docker |
| `GET /static/assets/index-CezIjX0-.js` (copia antigua compilada en Windows) | 404 |

**Conclusión.** Producción sirve el bundle compilado en Linux a partir del `frontend/src` actual, y el JavaScript antiguo ya no se sirve. Con el `buildCommand` de `render.yaml`, un fallo de compilación (por ejemplo, la falta de Node) habría mantenido la versión anterior. Por tanto, al menos un despliegue con la compilación nueva terminó bien, lo que coincide con lo que confirmó el usuario en la entrada anterior.

**No verificado.** Qué commit está activo (`09ed1ce`, del PR #24, o `d76d43a`, del PR #27): todos producen el mismo bundle. Tampoco se revisaron los avisos ni la duración del build. Para comprobarlo, abre en Render el servicio `aura-intelligence`, ve a **Events** y entra en el último despliegue. Revisa el commit marcado como *Live* y, al inicio del log, las versiones de `node` y `npm`.

## 2026-11-25 — `backend/static` sale de git

El usuario confirmó que el despliegue en Render con el build nuevo funcionó y autorizó quitar `backend/static` del repositorio.

**Cambio.**
- `git rm -r --cached backend/static` y `backend/static/` en `.gitignore`. Se quitaron `index.html` y dos recursos de `assets/`.
- `backend/main.py`: monta `/static` solo si la carpeta existe y, si no, registra un aviso. Sin sitio compilado, `/` responde con el mensaje de la API y las rutas de React devuelven 404 con `Sitio no compilado. Ejecuta 'npm run build' en frontend/.` Antes, sin la carpeta, la aplicación no arrancaba.
- `backend/tests/test_app_startup.py`: una prueba arranca con un sitio compilado simulado en una carpeta temporal y otra sin sitio. Ya no dependen de que exista `backend/static`.
- `docs/DESPLIEGUE.md` (sección 6), `README-ENTORNO.md` y los comentarios de `render.yaml` y `Dockerfile`, actualizados.

**Verificación local** (Python 3.11, Node 22):

| Verificación | Resultado |
|---|---|
| `python -m pytest -q` sin `backend/static` | 34 passed |
| Clon limpio de la rama: no contiene `backend/static` | correcto |
| `buildCommand` y `startCommand` de `render.yaml` sobre ese clon | `/`, `/login`, `/app/customers`, `/health` y recursos de `/static/assets/` → 200 |

**Para volver atrás:** revertir el commit que quitó la carpeta.

## 2026-11-25 — Plantilla del registro de oportunidades

**Rama:** `claude/determined-hamilton-ljygsk`, recreada desde `master` (`09ed1ce`). No está fusionada.

**Archivo nuevo:** `docs/comercial/plantillas/registro-oportunidades.xlsx`. Es la plantilla del `KIT-VENTAS.md` §7 y está vacía, salvo una fila de ejemplo ficticia marcada «EJEMPLO» que hay que borrar.

Contiene cinco hojas:

- **Leyenda:** cómo llenarla y avisos de datos personales.
- **Oportunidades:** listas desplegables para estado, canal, tamaño, software contable, plan y motivo de pérdida. Calcula el valor estimado del primer año, la comisión del 20 %, el vencimiento del registro del referido a 90 días y alertas.
- **Resumen:** embudo frente a las metas del `PLAN-COMERCIAL.md` §8 y regla de las 10 demos del §4.1.
- **Referidores:** contadores como prospectos de alianza, con sus referidos y su comisión.
- **Listas:** precios y parámetros, con su fuente en el plan comercial.

**Reglas que aplica:**

- El Piloto no genera comisión.
- La fila de ejemplo no cuenta en el resumen.
- «Cliente» se reserva para quien ya pagó.

**Verificación:**

- LibreOffice recalculó las 2.324 fórmulas sin errores.
- En una copia aparte, que luego se borró, se cargaron cuatro filas de prueba. Los resultados fueron los esperados:
  - Esencial anual: valor de COP 2.900.000 y comisión de COP 580.000.
  - Piloto: comisión de COP 0.
  - Alertas de «Próximo paso vencido» y «Falta motivo de pérdida».
  - Regla de las 10 demos: «Faltan 8 demos».

**Pendiente de tu parte:** las solicitudes de demo se borran a los 7 días según la política de privacidad. Si las copias a esta hoja las conservas más tiempo, primero actualiza la política o define un plazo para borrar los registros inactivos. No subas al repositorio la copia con datos reales.

**Clientes confirmados:** ninguno. **Ingresos registrados:** COP 0.
## 2026-11-25 — Actualización de dependencias del frontend (avisos de `npm audit`)

**Rama:** `claude/magical-cerf-238ltt` (creada desde `master` en `559e1f5`; sin fusión, lista para revisión)

### Motivo

La supervisión de hoy encontró 4 avisos de `npm audit` en `frontend/` (1 alto, 3 moderados): `vite 5.4.21` + `esbuild <=0.24.2` (solo afectan al servidor de desarrollo) y `react-router-dom`/`react-router 6.30.6` (GHSA-wrjc-x8rr-h8h6, GHSA-337j-9hxr-rhxg). Corregirlos exigía subir de versión mayor.

### Cambios

| Paquete | Antes | Después |
|---|---|---|
| vite | ^5.4.10 (5.4.21) | ^6.4.6 (esbuild 0.25.12) |
| @vitejs/plugin-react | ^4.3.3 | ^5.2.0 |
| react-router-dom | ^6.28.0 (6.30.6) | ^7.18.7 (react-router 7.18.7) |

- Se eligió Vite 6.4.x (no 8.x) porque corrige los avisos con el menor salto y mantiene compatibilidad con Node 18/20/22.
- No hizo falta tocar `App.tsx`, `pages/*.tsx` ni `vite.config.ts`: las importaciones desde `react-router-dom` (`Navigate`, `NavLink`, `Outlet`, `Route`, `Routes`, `Link`, `BrowserRouter`) siguen funcionando en v7.
- Render compila el sitio en cada despliegue desde el PR #23, y `backend/static/` ya no está en git desde el PR #27.

### Verificación

- `npm ci` y `npm run build` (tsc + vite) sin errores; `npm audit`: **0 vulnerabilidades**.
- `python -m pytest -q` en `backend/` (SQLite): **33 pasadas**. Nota: `pytest -q` a secas falla al importar `database`/`core` porque no añade `backend/` al `sys.path`; el CI ya usa `python -m pytest`.
- Navegador (Chromium) con `uvicorn main:app`: `/`, `/login` y `/privacidad` responden 200 y renderizan; `/app/customers` sin sesión redirige a `/login`; tras iniciar sesión carga «Clientes» y la navegación del panel funciona. Sin errores de JavaScript.
- Único error de consola: `GET /inventory` → 404 desde el Resumen. Es previo a este cambio (el backend aún no incluye `routers.inventory`, ver `backend/main.py`) y la página lo maneja sin romperse.

### Node del `Dockerfile`

`@vitejs/plugin-react` 5 exige Node `^20.19.0 || >=22.12.0`; Vite 6 admite `^20`. La imagen `node:20-alpine` trae hoy Node 20.20.2, y con esa versión `npm ci` y el build salieron idénticos (mismos hashes) sin avisos de engine, así que era compatible. Aun así, con aprobación del responsable, la imagen se cambió a **`node:22-alpine`**, porque Node 20 terminó su soporte en abril de 2026. Con Node 22 (22.23.5), `npm ci`, `npm run build` y `npm audit` (0 vulnerabilidades) pasan sin avisos de engine; plugin-react 5 exige `>=22.12.0`.

### Ruta del build en el `Dockerfile`

La misma corrección (`COPY --from=web /backend/static ./static`) llegó a `master` con el PR #23, «Compila el frontend en el despliegue de Render». Al fusionar `master` en esta rama se conservó esa versión del `Dockerfile` y de `README-ENTORNO.md`, y esta rama aporta solo el cambio a `node:22-alpine`. Ese PR también hace que Render compile el frontend en cada despliegue (`NODE_VERSION` 22.22.0, compatible con plugin-react 5, que exige `>=22.12.0`). Así, Render ya no usa la copia de `backend/static/` guardada en git.

Verificación de la imagen en esta rama: `docker build` completo. Solo para la prueba se usó una copia del Dockerfile con el certificado del proxy del entorno de verificación. `npm ci` y `npm run build` corrieron en `node:22-alpine`, y con el contenedor en marcha (SQLite), `/`, `/login`, `/privacidad`, `/app/customers`, `/health` y el JS del sitio respondieron 200.

### `backend/static` fuera de git (fusión con el PR #27)

Esta rama también quitó `backend/static` de git, pero el PR #27 llegó antes a `master` con el mismo cambio. Al fusionar se conservó la versión de `master` (`main.py`, `test_app_startup.py`, `.gitignore`, `docs/DESPLIEGUE.md`), y esta rama aporta solo `backend/static` en `.dockerignore`. Así, `docker build` no copia al contexto un build local viejo, y la imagen usa solo el sitio que compila su etapa `web`. Verificado: `docker build` completo, y en el contenedor `/`, `/login`, `/privacidad`, `/app/customers`, `/health` y el JS respondieron 200.

## 2026-11-25 — Docker verificado y `backend/static` recompilado

**Rama:** `claude/admiring-wright-nba927` (sin fusión). PR #24.

**Contexto.** En `master`, el `Dockerfile` copiaba `COPY --from=web /web/dist /srv/frontend/dist`. Esa ruta no existe, porque Vite compila en `../backend/static`, que en la etapa `web` es `/backend/static`. Sobre `559e1f5`, `docker build` fallaba en ese paso con `"/web/dist": not found`. El PR #23 ya corrigió esa línea (`COPY --from=web /backend/static ./static`), pero no se probó con Docker. Este PR se quedó con esa versión y añade la verificación.

**Verificación con Docker** (sobre el `Dockerfile` de `master`; para que el contenedor de pruebas pudiera salir a npm y PyPI por el proxy de red, se usó una copia temporal con el certificado del proxy):
- `docker build` termina sin errores.
- Dentro de la imagen, `static/index.html` apunta a `assets/index-xmmbltQo.js`, el archivo compilado en la etapa `web`.
- Con el contenedor en marcha, `GET /` y `GET /static/assets/index-xmmbltQo.js` devuelven HTTP 200.
- `docker-compose.prod.yml` (`build: .`), `docker-compose.yml/docker-compose.yml` (solo Postgres) y `docs/DESPLIEGUE.md` no mencionan `/srv/frontend/dist`.

**Recompilación de `backend/static`.** Se recompiló el frontend con `npm ci && npm run build` (incluye `tsc --noEmit`) y se versionó el resultado: `index-CezIjX0-.js` pasa a ser `index-xmmbltQo.js`. Es el mismo archivo que generan Docker (Node 20) y Node 22, así que el resultado es reproducible. Como ya se indicó en la entrada anterior, la copia previa no estaba desactualizada. El único texto distinto son los dos logotipos SVG incrustados, que en la copia anterior tenían saltos de línea CRLF porque se compiló en Windows. El resto son nombres del minificador. `index.html` pasa también de CRLF a LF. El CSS no cambia. El comportamiento del sitio no varía.

## 2026-11-25 — Render compila el frontend en cada despliegue

**Riesgo.** `render.yaml` desplegaba con `rootDir: backend` y solo `pip install`. Producción servía el `backend/static` guardado en git, así que un cambio en `frontend/src` sin `npm run build` ni commit de `backend/static` dejaba el sitio desactualizado sin aviso.

**Cambio.**
- `render.yaml`: sin `rootDir`. El build ejecuta `npm ci --include=dev && npm run build` en `frontend/` y luego `pip install -r backend/requirements.txt`. El arranque hace `cd backend && uvicorn ...`. Se fija `NODE_VERSION=22.22.0`. El build imprime primero `node --version` y `npm --version` para detectar enseguida si falta Node.
- `Dockerfile`: copiaba `/web/dist`, que no existe porque Vite compila en `../backend/static` (en esa etapa, `/backend/static`). Ahora copia esa carpeta a `backend/static`, que es de donde `backend/main.py` sirve el sitio. No se probó con Docker en esta sesión.
- `docs/DESPLIEGUE.md`: nueva sección 6 con el cambio, el riesgo del primer despliegue y los pasos en Render. La Shell de Render ahora abre en la raíz del repositorio, así que hay que hacer `cd backend` antes de los scripts.
- `README-ENTORNO.md`: corregida la carpeta de salida de `npm run build`.

**Verificación local** (copia limpia del repositorio, Python 3.11, Node 22.23.5):

| Verificación | Resultado |
|---|---|
| `buildCommand` de `render.yaml`, ejecutado desde la raíz | `tsc` y `vite build` correctos; dependencias de Python instaladas |
| `cd backend && python -m pytest -q` | 33 passed |
| `startCommand` de `render.yaml` con SQLite temporal | `/`, `/login`, `/app/customers` → 200 HTML; `/health` → 200; JS y CSS de `/static/assets/` → 200 |

`pytest -q` a secas falló en la recogida (`No module named 'database'`) porque el ejecutable de pytest del entorno no añade `backend/` a la ruta de importación. Con `python -m pytest` pasa; no es un efecto de este cambio.

El bundle compilado aquí tiene otro hash que el de `master`, pero la diferencia son solo nombres de variables del minificador: `backend/static` de `master` corresponde al `frontend/src` actual.

**Pendiente, con autorización del usuario.**
- Aplicar el cambio en Render y revisar el primer log de build (ver `docs/DESPLIEGUE.md`, sección 6). La documentación de Render no confirma de forma explícita que el runtime Python traiga Node; si falta, el build falla y Render mantiene la versión anterior.
- Después de un despliegue correcto, dejar de guardar `backend/static` en git. Antes hay que hacer que `backend/main.py` arranque aunque falte la carpeta. **No se borró nada.**

## 2026-11-25 — Posicionamiento frente a Siigo/Alegra y propuesta sobre el Plan Esencial

**Rama:** `claude/determined-hamilton-ljygsk`, creada desde `master` (`559e1f5`). Está sin fusionar y requiere tu revisión. No se envió ni se publicó nada.

**Origen.** Es la sección C–E de la investigación comercial del 25 de noviembre. Esa sección está en la rama `claude/laughing-curie-m34ua3`, que no se ha fusionado en `master`, y por eso no aparece en este archivo. Allí se detectó que el Plan Esencial (COP 290.000/mes) cuesta más que los planes pyme de Siigo y Alegra, lo que facilita la objeción "¿por qué pago más que por Siigo?".

**Verificación de precios (25-11-2026).**

- Las páginas oficiales de Siigo `siigo.com/planes/`, `/precios/` y `/planes-precios/` devolvieron HTTP 404. Las de Alegra `alegra.com/colombia/precios/` y `/contabilidad/precios/` cargaron, pero no mostraban planes. No se pudo confirmar ningún precio con el proveedor.
- Hay dos fuentes de terceros que coinciden entre sí: blog.alegra.com/colombia/alegra-vs-siigo-colombia/, actualizada el 16-07-2026, y guiadesoftware.com/blog/mejor-software-contabilidad-colombia, actualizada el 11-11-2026.
  - Siigo Nube Profesional: COP 145.993/mes con pago anual.
  - Siigo Nube Emprendedor: COP 191.327/mes con 3 usuarios, y COP 2.869.900/año a precio de lista.
  - Alegra: Emprendedor COP 74.900, Pyme COP 163.900, Pro COP 250.900 y Plus COP 319.900 al mes. Con pago anual hay un 25 % menos.
  - Ninguna de las dos fuentes indica el IVA.
- El rango anterior, COP 89.000–191.000, no recoge los extremos. El plan de entrada de Alegra cuesta menos, y Alegra Pro y Plus cuestan lo mismo o más que el Esencial. Además, Alegra Pyme ya incluye 2 bodegas.

**Cambios propuestos.**

- `docs/comercial/PLAN-COMERCIAL.md`:
  - §2: indica que el ICP ya usa Siigo o Alegra.
  - §3.1 (nuevo): posicionamiento como complemento. Recoge lo que no se promete, como la integración, y cuándo descalificar.
  - §4.1 (nuevo): tabla de precios de referencia con su fuente y fecha, las opciones A, B y C, y una recomendación.
  - §6.3: los contadores figuran como prospectos de alianza.
- `docs/comercial/KIT-VENTAS.md`:
  - §0 (nuevo): mensaje base.
  - §1: nueva variante para contadores, con respuestas de seguimiento y el cálculo de la comisión del 20 %.
  - §5: tres objeciones nuevas: "¿por qué pago más que por Siigo/Alegra?", "Siigo/Alegra ya maneja inventario" y "¿se conecta con mi Siigo/Alegra?".

**Recomendación de precios: opción A, aprobada por ti el 25-11-2026; no cambia ningún precio.** La opción A consiste en mantener el Esencial en COP 290.000, ofrecerlo después del Piloto y del Profesional, y presentarlo como servicio mensual de datos ordenados que complementa el software contable.

- Hoy no hay datos de ventas que justifiquen bajarlo.
- El descuento de fundador congelaría de por vida un precio más bajo.
- Regla de revisión: si al menos 3 de las primeras 10 demos se pierden por precio frente a Siigo o Alegra, se evalúa un plan inferior sin servicio (opción C).

**Pendientes para ti.**

1. ~~Decidir entre A, B o C.~~ Hecho: opción A aprobada el 25-11-2026.
2. ~~Definir por escrito si el Piloto cuenta para la comisión de referidos y en qué plazo se paga.~~ Hecho el 25-11-2026: el Piloto no cuenta, y la comisión se paga en los 30 días siguientes a cada pago del cliente (`PLAN-COMERCIAL.md` §6, `KIT-VENTAS.md` §1). Borrador del acuerdo de referidos añadido en `KIT-VENTAS.md` §8. Antes de firmar el primero falta: validarlo con un contador o abogado; completar los datos de cada acuerdo; el 25-11-2026 se aprobaron la vigencia del registro (90 días), la duración (un año), el preaviso (30 días) y la cláusula de controversias (30 días de arreglo directo y luego centro de conciliación); y confirmar el tratamiento del IVA y las retenciones.
3. Revisar las cifras en las webs de Siigo y Alegra antes de citarlas a un prospecto.
4. La rama `claude/laughing-curie-leps3u` cambia la marca a "EDITH Intelligence". Este cambio conserva "AURA", igual que `master`. Si fusionas ambas, habrá que unificar el nombre en las secciones nuevas.

**Clientes confirmados:** ninguno. **Ingresos registrados:** COP 0. Los contadores mencionados son prospectos de alianza, no clientes.

## 2026-11-25 — Precisión de precios en CSV y registro público en Docker

**Precios con tres decimales.** Si un producto tiene un precio numérico de `12.345`, el panel lo exporta como `12,345`. Al reimportar ese texto, el panel lo interpreta como `12345`. La API aplica la misma convención a los precios enviados como texto. El caso es ambiguo porque un único separador seguido de tres cifras también representa miles. Se comprobó que el importador convierte tanto `12,345` como `12.345` en `12345`, mientras que `1.250,75` se convierte en `1250.75`. Si se admiten precios con tres decimales, queda por definir un formato que conserve ese valor en la exportación y posterior importación. [Informe del 23 de noviembre](https://github.com/miguelate908/aura--intelligence/blob/5ba973fa28a0e14f4391b1107e3f431a19d44b20/docs/supervision/2026-11-23.md)

**Registro público en Docker.** El servicio `app` de `docker-compose.prod.yml` carga `.env.production`. Al resolver la configuración con `docker compose config` sobre una copia de `.env.production.example`, el entorno de la aplicación omitió `REGISTRATION_ENABLED`. En esas condiciones el backend habilita el registro público por defecto. Al añadir `REGISTRATION_ENABLED=false` a la copia, Compose pasó el valor al servicio y la función de configuración del backend devolvió `false`. El registro desactivado hace que `POST /auth/register` responda con HTTP 403.

Para un despliegue Docker que requiera altas privadas, configura `REGISTRATION_ENABLED=false` en su `.env.production`, recrea el servicio `app` y comprueba mediante `GET /auth/config` que `registration_enabled` sea `false`. El archivo `render.yaml` ya declara ese valor para Render. La verificación se realizó con la plantilla del repositorio y el código del backend; el valor efectivo de cada instalación depende de su entorno. [Bitácora del 22 de noviembre](https://github.com/miguelate908/aura--intelligence/blob/8242900bfc463f4da26f04bbb5c5f45cad85f98b/docs/bitacora/2026-11-22.md)

## 2026-11-24 — CORE-001: Migración de seguridad JWT (python-jose → PyJWT)

**Rama:** `claude/jwt-migration-pyjwt-6401df` (independiente de `master`; sin fusión automática)

### Motivo

`pip-audit` sobre `backend/requirements-dev.txt` reportaba, tras actualizar el resto de dependencias,
tres registros con dos identificadores distintos:

| Paquete | Versión | Identificador | Origen |
|---|---|---|---|
| ecdsa | 0.19.2 | PYSEC-2026-1325 (2 registros) | dependencia transitiva de python-jose |
| python-jose | 3.5.0 | PYSEC-2026-4298 | dependencia directa |

Ninguno tiene versión corregida publicada, por lo que la solución es retirar python-jose (y con él ecdsa).

### Inventario de uso de python-jose

Solo dos archivos lo importaban:

- `backend/core/security.py` — `from jose import JWTError, jwt` (validación de tokens).
- `backend/routers/auth.py` — `from jose import jwt` (emisión del token en `/auth/login`).

Ningún otro módulo importa `jose`, `ecdsa`, `rsa` ni `pyasn1`. `pip show` confirma que
`ecdsa`, `rsa` y `pyasn1` solo eran requeridos por python-jose, y `six` solo por ecdsa.

### Cambios

- `backend/requirements.txt`: `python-jose[cryptography]` → `PyJWT>=2.15.1,<3`
  (2.15.1 es la versión instalada y auditada sin vulnerabilidades conocidas).
- `backend/core/security.py`:
  - `import jwt` (PyJWT); `JWTError` → `jwt.InvalidTokenError` (base de expirado, firma inválida, mal formado y claim ausente).
  - `jwt.decode(..., algorithms=["HS256"], options={"require": ["sub", "exp"]})`: el token se rechaza si falta `sub` o `exp`.
    Antes, con python-jose, un token firmado sin `exp` se aceptaba indefinidamente.
  - `sub` se lee con `payload["sub"]` y se convierte a entero; cualquier fallo → 401.
- `backend/routers/auth.py`: `from jose import jwt` → `import jwt`. La llamada `jwt.encode(...)` es compatible sin cambios.
- `backend/tests/test_jwt_tokens.py` (nuevo, 13 pruebas): emisión HS256 con expiración de 30 min, login válido/erróneo,
  rechazo de tokens expirados, sin `exp`, sin `sub`, `sub` no numérico, usuario inexistente, otra clave, otro algoritmo (HS512),
  `alg: none`, payload manipulado, token mal formado y ausencia de token.

Sin cambios en: algoritmo (HS256), expiración (30 min), forma de la respuesta de `/auth/login`
(`access_token`, `token_type`, `expires_in`), lógica de aislamiento por empresa (`company_id` del usuario en base de datos),
secreto JWT ni base de datos.

### Verificación (entornos virtuales aislados; no se tocó el `.venv` de la copia principal)

| Verificación | Resultado |
|---|---|
| Pruebas antes de migrar (python-jose) | 12 passed |
| Pruebas tras migrar | 25 passed (12 existentes + 13 nuevas) |
| Pruebas tras desinstalar python-jose, ecdsa, rsa, pyasn1, six | 25 passed |
| Instalación limpia desde `requirements-dev.txt` | solo PyJWT 2.15.1; sin jose/ecdsa/rsa/pyasn1 |
| `pip check` | No broken requirements found |
| `pip-audit` (entorno) | No known vulnerabilities found |
| `pip-audit -r backend/requirements.txt` | No known vulnerabilities found |
| Aislamiento entre empresas (`test_user_can_only_read_and_write_data_for_their_company`, `test_assistant_chat_...`) | passed |

Prueba manual con `uvicorn` local (SQLite temporal y secreto de prueba, no el de producción):
registro 200, login 200 con `expires_in` 1800, token válido 200, token inválido 401, token expirado 401,
sin token 401, contraseña incorrecta 401.

### Notas y pendientes

- El aviso de `setuptools 65.5.0` que aparece en entornos virtuales recién creados con Python 3.11.9 viene del propio
  `venv`, no de `requirements.txt`; se resuelve con `pip install --upgrade setuptools` en el entorno.
- Los tokens emitidos con python-jose siguen siendo válidos con PyJWT (mismo formato, HS256, `sub` como cadena, `exp`).
- El `.venv` local de la copia principal aún tiene python-jose 3.5.0 y ecdsa 0.19.2, porque `master` todavía los usa.
  Tras fusionar el PR: `pip uninstall python-jose ecdsa rsa pyasn1 six` y `pip install -r backend/requirements.txt`.
  Hecho el 2026-11-25: ver «Limpieza de python-jose en el `.venv` local y en `backend/.runtime-deps`».
- No se avanzó a CORE-002.
