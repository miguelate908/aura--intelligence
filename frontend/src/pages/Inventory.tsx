import { FormEvent, useCallback, useEffect, useState } from "react";
import { api } from "../api";
import { normalize, parseCsv, toCsv } from "../csv";

type Product = { id: number; sku: string; name: string };
type Warehouse = { id: number; name: string; location: string | null };
type ImportError = { row: number; error: string };
type Difference = { sku: string; product_name: string; warehouse_name: string; previous: number; quantity: number; difference: number };

// Encabezados aceptados (sin tildes ni mayúsculas) -> campo de la API.
const COLUMNS: Record<string, string> = {
  sku: "sku", codigo: "sku", referencia: "sku",
  bodega: "warehouse", almacen: "warehouse", warehouse: "warehouse",
  existencias: "quantity", cantidad: "quantity", stock: "quantity", quantity: "quantity",
  minimo: "minimum_quantity", "stock minimo": "minimum_quantity", "cantidad minima": "minimum_quantity", minimum_quantity: "minimum_quantity",
  "en sistema": "system_quantity",
};
const TEMPLATE = `data:text/csv;charset=utf-8,${encodeURIComponent("\uFEFFSKU;Bodega;Existencias;Mínimo\r\n")}`;

type Stock = {
  id: number;
  product_id: number;
  product_name: string;
  warehouse_id: number;
  warehouse_name: string;
  quantity: number;
  minimum_quantity: number;
};

// Stock bajo = existencias en el mínimo o por debajo (misma regla que el resumen del panel).
const download = (csv: string, name: string) => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
  a.download = `${name}-${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 0);
};

const isLow = (row: Stock) => row.quantity <= row.minimum_quantity;
const shortfall = (row: Stock) => Math.max(row.minimum_quantity - row.quantity, 0);
const statusLabel = (row: Stock) => (row.quantity === 0 ? "Agotado" : isLow(row) ? "Stock bajo" : "Disponible");

export default function Inventory() {
  const [products, setProducts] = useState<Product[]>([]);
  const [warehouses, setWarehouses] = useState<Warehouse[]>([]);
  const [rows, setRows] = useState<Stock[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [onlyLow, setOnlyLow] = useState(false);
  const [importing, setImporting] = useState(false);
  const [importErrors, setImportErrors] = useState<ImportError[]>([]);
  // Filas de una hoja de conteo desactualizada, a la espera de que el usuario decida si las importa igual.
  const [staleRows, setStaleRows] = useState<Record<string, string>[]>([]);
  const [differences, setDifferences] = useState<Difference[]>([]);

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const [productRows, warehouseRows, stockRows] = await Promise.all([
        api<Product[]>("/products/"),
        api<Warehouse[]>("/warehouses/"),
        api<Stock[]>("/inventory"),
      ]);
      setProducts(productRows);
      setWarehouses(warehouseRows);
      setRows(stockRows);
    } catch (x) {
      setError(x instanceof Error ? x.message : "No se pudo cargar el inventario.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  const importCsv = async (file: File) => {
    setError(""); setNotice(""); setImportErrors([]); setDifferences([]); setStaleRows([]);
    const table = parseCsv(await file.text());
    if (table.length < 2) { setError("El archivo no tiene filas de datos."); return; }
    const cols = table[0].map((h) => COLUMNS[normalize(h)]);
    const missing = [["sku", "SKU"], ["warehouse", "Bodega"], ["quantity", "Existencias"]].filter(([k]) => !cols.includes(k)).map(([, l]) => l);
    if (missing.length) { setError(`Faltan columnas obligatorias: ${missing.join(", ")}.`); return; }
    const payload = table.slice(1).map((cells) => {
      const row: Record<string, string> = {};
      cols.forEach((name, i) => { if (name) row[name] = (cells[i] ?? "").trim(); });
      return row;
    });
    await sendImport(payload);
  };

  const sendImport = async (payload: Record<string, string>[]) => {
    setError(""); setNotice(""); setImportErrors([]); setDifferences([]); setStaleRows([]);
    setImporting(true);
    try {
      const r = await api<{ created: number; updated: number; differences?: Difference[] }>("/import/inventory", "POST", { rows: payload });
      setNotice(`Existencias importadas: ${r.created} nueva(s) y ${r.updated} actualizada(s).${r.updated > 0 && r.differences?.length === 0 ? " Ninguna cantidad cambió." : ""}`);
      setDifferences(r.differences ?? []);
      await load();
    } catch (x: any) {
      setError(x instanceof Error ? x.message : "No se pudo importar el archivo.");
      setImportErrors(x?.detail?.errors ?? []);
      if (x?.detail?.stale) setStaleRows(payload);
    } finally {
      setImporting(false);
    }
  };

  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (saving) return;
    const form = event.currentTarget;
    const data = new FormData(form);
    setSaving(true);
    setError("");
    setNotice("");
    try {
      await api("/inventory", "POST", {
        product_id: Number(data.get("product_id")),
        warehouse_id: Number(data.get("warehouse_id")),
        quantity: Number(data.get("quantity")),
        minimum_quantity: Number(data.get("minimum_quantity")),
      });
      form.reset();
      setNotice("Existencias guardadas.");
      await load();
    } catch (x) {
      setError(x instanceof Error ? x.message : "No se pudo guardar el inventario.");
    } finally {
      setSaving(false);
    }
  };

  const skuById = new Map(products.map((p) => [p.id, p.sku]));
  const lowRows = rows.filter(isLow);
  const visible = onlyLow ? lowRows : rows;

  // Lista de reposición: solo lo que está en el mínimo o por debajo, con el faltante para llegar al mínimo.
  const exportRestock = () => {
    const data = lowRows.map((r) => [skuById.get(r.product_id) ?? "", r.product_name, r.warehouse_name, r.quantity, r.minimum_quantity, shortfall(r), statusLabel(r)]);
    download(toCsv(["SKU", "Producto", "Bodega", "Existencias", "Mínimo", "Faltante para el mínimo", "Estado"], data), "reposicion");
  };

  // Hoja de conteo físico: todas las existencias en el formato de importación. «Producto» es de referencia y
  // «En sistema» permite avisar si las existencias cambiaron después de exportar; se anota lo contado en «Existencias» y se vuelve a importar el archivo.
  const exportCount = () => {
    const data = rows.map((r) => [skuById.get(r.product_id) ?? "", r.product_name, r.warehouse_name, r.quantity, r.quantity, r.minimum_quantity]);
    download(toCsv(["SKU", "Producto", "Bodega", "En sistema", "Existencias", "Mínimo"], data), "conteo-inventario");
  };

  // Diferencias de la última importación: lo que había en el sistema frente a lo contado. Solo se descargan
  // ahora; en el historial queda el resumen (número de diferencias y unidades de más y de menos).
  const exportDifferences = () => {
    const data = differences.map((d) => [d.sku, d.product_name, d.warehouse_name, d.previous, d.quantity, d.difference]);
    download(toCsv(["SKU", "Producto", "Bodega", "Antes", "Contado", "Diferencia"], data), "diferencias-inventario");
  };

  return (
    <>
      <h2>Inventario</h2>
      <p className="mut">Registra existencias por producto y bodega. Si la combinación ya existe, se actualiza.</p>
      {(products.length === 0 || warehouses.length === 0) && !loading && (
        <div className="card mut">Crea al menos un producto y una bodega antes de registrar existencias.</div>
      )}
      {products.length > 0 && warehouses.length > 0 && (
        <form className="card grid" onSubmit={submit}>
          <div>
            <label htmlFor="inventory-product">Producto</label>
            <select id="inventory-product" name="product_id" required defaultValue="">
              <option value="" disabled>Selecciona un producto</option>
              {products.map((product) => <option key={product.id} value={product.id}>{product.sku} · {product.name}</option>)}
            </select>
          </div>
          <div>
            <label htmlFor="inventory-warehouse">Bodega</label>
            <select id="inventory-warehouse" name="warehouse_id" required defaultValue="">
              <option value="" disabled>Selecciona una bodega</option>
              {warehouses.map((warehouse) => <option key={warehouse.id} value={warehouse.id}>{warehouse.name}</option>)}
            </select>
          </div>
          <div>
            <label htmlFor="inventory-quantity">Existencias</label>
            <input id="inventory-quantity" name="quantity" type="number" min="0" step="1" defaultValue="0" required />
          </div>
          <div>
            <label htmlFor="inventory-minimum">Avisar cuando queden</label>
            <input id="inventory-minimum" name="minimum_quantity" type="number" min="0" step="1" defaultValue="0" required />
          </div>
          <button disabled={saving}>{saving ? "Guardando…" : "Guardar existencias"}</button>
        </form>
      )}
      {products.length > 0 && warehouses.length > 0 && (
        <div className="card import">
          <label htmlFor="csv-inventory">Importar existencias desde CSV</label>
          <input id="csv-inventory" type="file" accept=".csv,text/csv" disabled={importing}
            onChange={(e) => { const f = e.target.files?.[0]; e.target.value = ""; if (f) void importCsv(f); }} />
          <span className="mut">
            {importing ? "Importando…" : <>Columnas: SKU, Bodega, Existencias y Mínimo (opcional; si lo dejas vacío se conserva el mínimo actual). El SKU y la bodega deben existir; si la combinación ya tiene existencias, se actualizan. Si una fila tiene errores no se importa ninguna. <a href={TEMPLATE} download="plantilla-existencias.csv">Descargar plantilla</a></>}
          </span>
        </div>
      )}
      {error && <p className="err" role="alert">{error}</p>}
      {importErrors.length > 0 && (
        <ul className="err">{importErrors.map((e) => <li key={e.row}>Fila {e.row + 1} del archivo: {e.error}</li>)}</ul>
      )}
      {staleRows.length > 0 && (
        <div className="card">
          <b>La hoja de conteo está desactualizada</b>
          <p className="mut">Alguien cambió esas existencias después de exportarla. Exporta una hoja nueva y revisa esos productos, o importa lo contado de todas formas: reemplazará las cantidades actuales.</p>
          <button type="button" className="ghost" disabled={importing}
            onClick={() => void sendImport(staleRows.map(({ system_quantity: _, ...row }) => row))}>Importar de todas formas</button>
        </div>
      )}
      {notice && <p className="ok" role="status">{notice}</p>}
      {differences.length > 0 && (
        <div className="card">
          <b>Diferencias de esta importación ({differences.length})</b>
          <p className="mut">Existencias que ya estaban registradas y cambiaron de cantidad. Descarga el detalle antes de salir de esta página: el historial solo guarda el resumen.</p>
          <div className="tw">
            <table>
              <thead><tr><th>Producto</th><th>Diferencia</th><th>Antes</th><th>Contado</th><th>Bodega</th></tr></thead>
              <tbody>{differences.slice(0, 20).map((d) => (
                <tr key={`${d.sku}|${d.warehouse_name}`}>
                  <td>{d.product_name}</td>
                  <td className={d.difference < 0 ? "err" : "ok"}>{d.difference > 0 ? `+${d.difference}` : d.difference}</td>
                  <td>{d.previous}</td>
                  <td>{d.quantity}</td>
                  <td>{d.warehouse_name}</td>
                </tr>
              ))}</tbody>
            </table>
          </div>
          {differences.length > 20 && <p className="mut">Se muestran 20 de {differences.length}. El archivo las incluye todas.</p>}
          <button type="button" className="ghost" style={{ marginTop: "12px" }} onClick={exportDifferences}>Descargar diferencias</button>
        </div>
      )}
      {rows.length > 0 && (
        <div className="card" style={{ display: "flex", flexWrap: "wrap", gap: "12px", alignItems: "center" }}>
          <label style={{ display: "flex", gap: "6px", alignItems: "center", margin: 0 }}>
            <input type="checkbox" checked={onlyLow} onChange={(e) => setOnlyLow(e.target.checked)} style={{ width: "auto" }} />
            Solo por reponer ({lowRows.length})
          </label>
          <button type="button" className="ghost" disabled={lowRows.length === 0} onClick={exportRestock}
            title="Descarga en un archivo para Excel los productos en el mínimo o por debajo, con el faltante para llegar al mínimo">Exportar lista de reposición</button>
          <button type="button" className="ghost" onClick={exportCount}
            title="Descarga todas las existencias para el conteo físico. Anota lo contado en la columna Existencias y vuelve a importar el archivo aquí">Exportar hoja de conteo</button>
        </div>
      )}
      <div className="card tw">
        {loading ? <span className="mut">Cargando inventario…</span> : rows.length === 0 ? <span className="mut">Aún no hay existencias registradas.</span> : visible.length === 0 ? <span className="mut">Nada por reponer: todas las existencias están por encima del mínimo.</span> : (
          <table>
            <thead><tr><th>Producto</th><th>Bodega</th><th>Existencias</th><th>Mínimo</th><th>Faltante</th><th>Estado</th></tr></thead>
            <tbody>{visible.map((row) => (
              <tr key={row.id}>
                <td>{row.product_name}</td>
                <td>{row.warehouse_name}</td>
                <td>{row.quantity}</td>
                <td>{row.minimum_quantity}</td>
                <td>{shortfall(row) || "–"}</td>
                <td className={isLow(row) ? "err" : "ok"}>{statusLabel(row)}</td>
              </tr>
            ))}</tbody>
          </table>
        )}
      </div>
    </>
  );
}
