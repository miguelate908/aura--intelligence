import re
import unicodedata
 
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import case, func, or_
from sqlalchemy.orm import Session
 
from core.security import get_current_user
from database import get_db
from models import Company, Customer, Event, Inventory, Product, User, Warehouse
from routers.imports import normalize_price
 
router = APIRouter(prefix="/assistant", tags=["Assistant"])
 
MAX_ITEMS = 10
 
 
class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)
 
 
class ChatResponse(BaseModel):
    reply: str
    intent: str
 
 
def _norm(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn")
 
 
def _has(text: str, *words: str) -> bool:
    return any(w in text for w in words)
 
 
def _money(value) -> str:
    """Formato de Colombia: 18.500 · 18.500,50 (sin decimales cuando son cero)."""
    text = f"{(value or 0):,.2f}".removesuffix(".00")
    return text.translate(str.maketrans(",.", ".,"))


_AMOUNT = re.compile(r"(\d+(?:[.,]\d+)*)(?:\s*(mil millones|millon(?:es)?|mil)\b)?")
_MULTIPLIER = {"mil": 1_000, "millon": 1_000_000, "millones": 1_000_000, "mil millones": 1_000_000_000}


def _amount(t: str) -> tuple[float | None, str]:
    """Primer importe del texto normalizado, con las reglas de la importación: «100.000» es cien mil.

    Devuelve (valor, texto encontrado). El valor es None si no hay número o si es ambiguo («1.2.3»).
    """
    found = _AMOUNT.search(t)
    if not found:
        return None, ""
    try:
        return float(normalize_price(found.group(1))) * _MULTIPLIER.get(found.group(2), 1), found.group()
    except ValueError:
        return None, found.group()
 
 
def _lines(items) -> str:
    return "\n".join(f"- {i}" for i in items)
 
 
def _count(db: Session, model, cid: int) -> int:
    return db.query(func.count(model.id)).filter(model.company_id == cid).scalar() or 0
 
 
def _summary(db: Session, cid: int) -> str:
    company = db.query(Company).filter(Company.id == cid).first()
    name = company.name if company else "tu empresa"
    return (
        f"Resumen de {name}:\n"
        f"- Clientes: {_count(db, Customer, cid)}\n"
        f"- Productos: {_count(db, Product, cid)}\n"
        f"- Bodegas: {_count(db, Warehouse, cid)}\n"
        f"- Eventos registrados: {_count(db, Event, cid)}"
    )
 
 
def _customers(db: Session, cid: int, t: str) -> str:
    total = _count(db, Customer, cid)
    if total == 0:
        return "Todavía no tienes clientes registrados."
    if _has(t, "cuantos", "cuantas", "total", "numero"):
        return f"Tienes {total} cliente(s) registrado(s)."
    rows = db.query(Customer).filter(Customer.company_id == cid).order_by(Customer.id.desc()).limit(MAX_ITEMS).all()
    extra = f"\n(Mostrando {len(rows)} de {total})" if total > len(rows) else ""
    return "Tus clientes más recientes:\n" + _lines(
        f"{c.name}" + (f" · {c.email}" if c.email else "") for c in rows
    ) + extra
 
 
def _products(db: Session, cid: int, t: str) -> str:
    q = db.query(Product).filter(Product.company_id == cid)
    total = q.count()
    if total == 0:
        return "Todavía no tienes productos registrados."
    if _has(t, "cuantos", "cuantas", "total", "numero"):
        return f"Tienes {total} producto(s) registrado(s)."
    limit, written = _amount(t)
    if written:
        if limit is None:
            return f"No entendí el valor «{written}». Escríbelo, por ejemplo, así: 100.000 o 100 mil."
        if _has(t, "mayor", "mas de", "superior", "arriba"):
            q = q.filter(Product.price > limit)
            title = f"Productos con precio mayor a {_money(limit)}:"
        elif _has(t, "menor", "menos de", "inferior", "debajo", "barato"):
            q = q.filter(Product.price < limit)
            title = f"Productos con precio menor a {_money(limit)}:"
        else:
            q, title = q.order_by(Product.id.desc()), "Tus productos:"
    elif _has(t, "mas caro", "mas costoso"):
        q, title = q.order_by(Product.price.desc()), "Tus productos más caros:"
    elif _has(t, "mas barato", "mas economico"):
        q, title = q.order_by(Product.price.asc()), "Tus productos más económicos:"
    else:
        q, title = q.order_by(Product.id.desc()), "Tus productos más recientes:"
    rows = q.limit(MAX_ITEMS).all()
    if not rows:
        return "No encontré productos con ese criterio."
    return title + "\n" + _lines(f"{p.name} (SKU {p.sku}) · {_money(p.price)}" for p in rows)
 
 
def _warehouses(db: Session, cid: int, t: str) -> str:
    rows = db.query(Warehouse).filter(Warehouse.company_id == cid).limit(MAX_ITEMS).all()
    if not rows:
        return "Todavía no tienes bodegas registradas."
    if _has(t, "cuantos", "cuantas", "total", "numero"):
        return f"Tienes {_count(db, Warehouse, cid)} bodega(s)."
    return "Tus bodegas:\n" + _lines(f"{w.name}" + (f" · {w.location}" if w.location else "") for w in rows)
 
 
def _events(db: Session, cid: int) -> str:
    rows = db.query(Event).filter(Event.company_id == cid).order_by(Event.id.desc()).limit(5).all()
    if not rows:
        return "Todavía no hay actividad registrada."
    return "Actividad reciente:\n" + _lines(f"{e.event_type}: {e.description or 'sin descripción'}" for e in rows)
 
 
def _search(db: Session, cid: int, raw: str) -> str:
    term = re.sub(r"^\s*(busca|buscar|encuentra|encontrar)\s+", "", raw, flags=re.I).strip()
    if len(term) < 2:
        return "¿Qué quieres buscar? Escribe, por ejemplo: busca Juan."
    like = f"%{term}%"
    cust = db.query(Customer).filter(Customer.company_id == cid, Customer.name.ilike(like)).limit(5).all()
    prod = db.query(Product).filter(Product.company_id == cid, or_(Product.name.ilike(like), Product.sku.ilike(like))).limit(5).all()
    if not cust and not prod:
        return f"No encontré resultados para «{term}»."
    out = []
    if cust:
        out.append("Clientes:\n" + _lines(c.name for c in cust))
    if prod:
        out.append("Productos:\n" + _lines(f"{p.name} (SKU {p.sku}) · {_money(p.price)}" for p in prod))
    return "\n\n".join(out)
 
 
def _dupes(db: Session, column, cid: int, model) -> list:
    """Valores repetidos (sin distinguir mayúsculas ni espacios) dentro de la empresa."""
    key = func.lower(func.trim(column))
    return (
        db.query(key, func.count(model.id))
        .filter(model.company_id == cid, column.isnot(None), func.trim(column) != "")
        .group_by(key)
        .having(func.count(model.id) > 1)
        .order_by(func.count(model.id).desc(), key)
        .limit(5)
        .all()
    )


_NAME_STOPWORDS = {"de", "del", "la", "el", "los", "las", "con", "por", "para", "y", "x", "en"}


def _name_key(name: str) -> frozenset:
    """Clave para comparar nombres de producto sin importar mayúsculas, tildes,
    signos, orden de las palabras ni la «x» de las presentaciones (x100 = 100)."""
    words = re.sub(r"[^a-z0-9/]+", " ", _norm(name or "")).split()
    words = [re.sub(r"^x(?=\d)", "", w) for w in words]
    return frozenset(w for w in words if w and w not in _NAME_STOPWORDS)


def _similar_products(db: Session, cid: int) -> list[list[Product]]:
    """Grupos de productos con nombre equivalente y SKU distinto (posibles duplicados)."""
    groups: dict[frozenset, list[Product]] = {}
    rows = (
        db.query(Product)
        .filter(Product.company_id == cid, func.coalesce(func.trim(Product.name), "") != "")
        .order_by(Product.id)
        .all()
    )
    for p in rows:
        key = _name_key(p.name)
        if key:
            groups.setdefault(key, []).append(p)
    out = []
    for items in groups.values():
        skus = {(p.sku or "").strip().lower() for p in items}
        if len(items) > 1 and len(skus) > 1:
            out.append(items)
    out.sort(key=lambda g: (-len(g), g[0].id))
    return out[:5]


def _quality(db: Session, cid: int) -> str:
    customers = _count(db, Customer, cid)
    products = _count(db, Product, cid)
    if customers == 0 and products == 0:
        return "Todavía no hay datos que revisar. Importa clientes o productos primero."
    findings = []
    if customers:
        no_contact = (
            db.query(func.count(Customer.id))
            .filter(
                Customer.company_id == cid,
                func.coalesce(func.trim(Customer.email), "") == "",
                func.coalesce(func.trim(Customer.phone), "") == "",
            )
            .scalar() or 0
        )
        if no_contact:
            findings.append(f"{no_contact} de {customers} cliente(s) sin correo ni teléfono: no se pueden contactar.")
        for email, n in _dupes(db, Customer.email, cid, Customer):
            findings.append(f"Correo repetido en {n} clientes: {email}")
        for name, n in _dupes(db, Customer.name, cid, Customer):
            findings.append(f"Nombre de cliente repetido {n} veces: {name}")
    if products:
        zero = (
            db.query(func.count(Product.id))
            .filter(Product.company_id == cid, func.coalesce(Product.price, 0) <= 0)
            .scalar() or 0
        )
        if zero:
            findings.append(f"{zero} de {products} producto(s) con precio 0 o sin precio.")
        for sku, n in _dupes(db, Product.sku, cid, Product):
            findings.append(f"SKU repetido en {n} productos: {sku}")
        for group in _similar_products(db, cid):
            listed = " · ".join(f"{p.sku or 'sin SKU'} «{p.name.strip()}»" for p in group)
            findings.append(f"Posible producto duplicado con distinto SKU: {listed}")
    header = f"Revisión de calidad de datos ({customers} cliente(s), {products} producto(s)):"
    if not findings:
        return header + "\nNo encontré problemas: sin duplicados, sin precios en 0 y todos los clientes tienen un dato de contacto."
    return header + "\n" + _lines(findings) + "\n\nCorrígelos en Clientes o Productos, o vuelve a importar el CSV corregido."


STOCK_WORDS = ("stock", "existencia", "reponer", "reposicion", "agotad", "reabastec")


def _stock(db: Session, cid: int) -> str:
    """Existencias en o por debajo del mínimo: la misma regla que «Stock bajo» en el panel."""
    base = (
        db.query(Inventory, Product.name, Product.sku, Warehouse.name)
        .join(Product, Product.id == Inventory.product_id)
        .join(Warehouse, Warehouse.id == Inventory.warehouse_id)
        .filter(Product.company_id == cid, Warehouse.company_id == cid)
    )
    tracked = base.count()
    if tracked == 0:
        return "Todavía no has registrado existencias. Regístralas en Inventario para saber qué reponer."
    low_q = base.filter(Inventory.quantity <= Inventory.minimum_quantity)
    low = low_q.count()
    if low == 0:
        return f"Ninguna de tus {tracked} existencia(s) registradas está en el mínimo o por debajo."
    rows = (
        low_q.order_by(
            case((Inventory.quantity == 0, 0), else_=1),  # agotados primero: ya se están perdiendo ventas
            (Inventory.minimum_quantity - Inventory.quantity).desc(),
            Product.name,
            Warehouse.name,
        )
        .limit(MAX_ITEMS)
        .all()
    )
    items = []
    for item, product, sku, warehouse in rows:
        status = "agotado" if item.quantity == 0 else f"quedan {item.quantity}"
        missing = item.minimum_quantity - item.quantity
        hint = f"; faltan {missing} para el mínimo" if missing > 0 else ""
        items.append(f"{product} (SKU {sku}) en {warehouse}: {status} (mínimo {item.minimum_quantity}{hint})")
    extra = f"\n(Mostrando {len(rows)} de {low})" if low > len(rows) else ""
    return (
        f"Productos para reponer ({low} de {tracked} existencia(s) en el mínimo o por debajo):\n"
        + _lines(items) + extra
    )


# Palabras de la pregunta que no identifican al producto.
_LEVEL_FILLER = {
    "cuanto", "cuanta", "cuantos", "cuantas", "que", "cantidad", "hay", "queda", "quedan", "tengo", "tenemos", "tiene",
    "nos", "me", "a", "al", "de", "del", "el", "la", "los", "las", "un", "una", "y", "x", "en", "con", "por", "para",
    "mi", "mis", "todas", "todos", "total", "hoy", "ahora", "disponible", "disponibles", "unidad", "unidades", "stock",
    "existencia", "existencias", "inventario", "producto", "productos", "articulo", "articulos", "sku",
    "bodega", "bodegas", "almacen", "almacenes",
}
_LEVEL_QUESTION = re.compile(r"\b(cuant[oa]s?|cantidad|(stock|existencias?|inventario) del?)\b")
# Preguntas que ya responde otra consulta: clientes, precios o productos por reponer.
_LEVEL_OTHER = ("cliente", "precio", "vale", "cuesta", "reponer", "reposicion", "agotad", "reabastec", "bajo", "minimo")


def _tokens(text: str) -> list[str]:
    """Separa letras y números: «5kg» y «5 kg», o «TOR-001» y «tor 001», son equivalentes."""
    return re.findall(r"[a-z]+|\d+", _norm(text or ""))


def _matches(term: str, words: list[str]) -> bool:
    if term.isdigit() or len(term) < 4:
        return term in words  # «5» no debe encontrar «500»
    stem = re.sub(r"(es|s)$", "", term) if len(term) > 4 else term  # tornillos -> tornillo
    return any(w.startswith(stem) for w in words)


def _stock_level(db: Session, cid: int, t: str) -> str | None:
    """«¿Cuánto hay de arroz?»: existencias por bodega de los productos que coinciden.

    Devuelve None si la pregunta no es sobre las existencias de un producto concreto.
    """
    if not _LEVEL_QUESTION.search(t) or _has(t, *_LEVEL_OTHER):
        return None
    text = " ".join(t.split())
    chosen: list[int] = []
    warehouses = db.query(Warehouse).filter(Warehouse.company_id == cid).all()
    for w in sorted(warehouses, key=lambda w: -len(w.name)):
        name = " ".join(_norm(w.name).split())
        pattern = rf"\b(?:en|del?) (?:el |la |mi )?{re.escape(name)}(?!\w)"
        if name and re.search(pattern, text):
            same = [x.id for x in warehouses if " ".join(_norm(x.name).split()) == name]
            chosen += same
            text = re.sub(pattern, " ", text)
    terms = [w for w in _tokens(text) if w not in _LEVEL_FILLER]
    if not terms:
        return None

    products = db.query(Product).filter(Product.company_id == cid).order_by(Product.name, Product.id).all()
    found = [p for p in products if _tokens(p.sku) == terms]  # un SKU exacto tiene prioridad
    if not found:
        found = [p for p in products if all(_matches(x, _tokens(p.name) + _tokens(p.sku)) for x in terms)]
    label = " ".join(terms)
    if not found:
        if _has(t, "hay", "queda", *STOCK_WORDS):
            return f"No encontré productos que coincidan con «{label}». Prueba con parte del nombre o con el SKU."
        return None

    shown = found[:MAX_ITEMS]
    rows = (
        db.query(Inventory.product_id, Warehouse.name, Inventory.quantity)
        .join(Warehouse, Warehouse.id == Inventory.warehouse_id)
        .filter(Warehouse.company_id == cid, Inventory.product_id.in_([p.id for p in shown]))
        .order_by(Warehouse.name, Warehouse.id)
    )
    if chosen:
        rows = rows.filter(Warehouse.id.in_(chosen))
    levels: dict[int, list[tuple[str, int]]] = {}
    for product_id, warehouse, quantity in rows:
        levels.setdefault(product_id, []).append((warehouse, quantity))
    items = []
    for p in shown:
        level = levels.get(p.id)
        if not level:
            detail = "sin existencias registradas" + (" en esa bodega" if chosen else "")
        elif len(level) == 1:
            detail = f"{_money(level[0][1])} en {level[0][0]}"
        else:
            detail = f"{_money(sum(q for _, q in level))} en total ({' · '.join(f'{w}: {_money(q)}' for w, q in level)})"
        items.append(f"{p.name} (SKU {p.sku}): {detail}")
    extra = f"\n(Mostrando {len(shown)} de {len(found)})" if len(found) > len(shown) else ""
    return f"Existencias de «{label}»:\n" + _lines(items) + extra


HELP = (
    "Puedo ayudarte con información de tu empresa. Prueba con:\n"
    "- «Resumen de mi empresa»\n"
    "- «¿Cuántos clientes tengo?»\n"
    "- «Productos con precio mayor a 10.000»\n"
    "- «¿Qué bodegas tengo?»\n"
    "- «Actividad reciente»\n"
    "- «Revisa la calidad de mis datos»\n"
    "- «¿Qué productos debo reponer?»\n"
    "- «¿Cuánto hay de arroz?», con el nombre o el SKU de tu producto\n"
    "- «Busca <nombre>»"
)
 
 
@router.post("/chat", response_model=ChatResponse)
def chat(body: ChatRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    cid = current_user.company_id  # siempre la empresa del token: nunca se acepta otra
    raw = body.message.strip()
    t = _norm(raw)
 
    if _has(t, "ayuda", "que puedes", "que sabes", "como funciona") or t in ("hola", "buenas", "hey"):
        intent, reply = "help", HELP
    elif t.startswith(("busca", "buscar", "encuentra")):
        intent, reply = "search", _search(db, cid, raw)
    elif _has(t, "resumen", "general", "panorama", "estado de mi empresa"):
        intent, reply = "summary", _summary(db, cid)
    elif _has(t, "calidad", "duplicad", "repetid", "incomplet", "revisa mis datos", "revisa los datos"):
        intent, reply = "quality", _quality(db, cid)
    elif _has(t, "evento", "actividad", "historial") or (
        _has(t, "reciente") and not _has(t, "cliente", "producto", "bodega", "almacen")
    ):
        intent, reply = "events", _events(db, cid)
    elif (level := _stock_level(db, cid, t)) is not None:
        intent, reply = "stock_level", level
    elif _has(t, *STOCK_WORDS) or (_has(t, "inventario") and not _has(t, "bodega", "almacen")):
        intent, reply = "stock", _stock(db, cid)
    elif _has(t, "cliente"):
        intent, reply = "customers", _customers(db, cid, t)
    elif _has(t, "producto", "precio", "sku", "articulo"):
        intent, reply = "products", _products(db, cid, t)
    elif _has(t, "bodega", "almacen", "inventario"):
        intent, reply = "warehouses", _warehouses(db, cid, t)
    else:
        intent = "fallback"
        reply = "No tengo información para responder eso con seguridad.\n\n" + HELP

    return ChatResponse(reply=reply, intent=intent)
