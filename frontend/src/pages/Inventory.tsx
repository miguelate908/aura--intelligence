import { FormEvent, useCallback, useEffect, useState } from "react";
import { api } from "../api";
import { toCsv } from "../csv";

type Product = { id: number; sku: string; name: string };
type Warehouse = { id: number; name: string; location: string | null };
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

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const [productRows, warehouseRows, stockRows] = await Promise.all([
        api<Product[]>("/products"),
        api<Warehouse[]>("/warehouses"),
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
    const blob = new Blob([toCsv(["SKU", "Producto", "Bodega", "Existencias", "Mínimo", "Faltante para el mínimo", "Estado"], data)], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `reposicion-${new Date().toISOString().slice(0, 10)}.csv`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 0);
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
      {error && <p className="err" role="alert">{error}</p>}
      {notice && <p className="ok" role="status">{notice}</p>}
      {rows.length > 0 && (
        <div className="card" style={{ display: "flex", flexWrap: "wrap", gap: "12px", alignItems: "center" }}>
          <label style={{ display: "flex", gap: "6px", alignItems: "center", margin: 0 }}>
            <input type="checkbox" checked={onlyLow} onChange={(e) => setOnlyLow(e.target.checked)} style={{ width: "auto" }} />
            Solo por reponer ({lowRows.length})
          </label>
          <button type="button" className="ghost" disabled={lowRows.length === 0} onClick={exportRestock}
            title="Descarga en un archivo para Excel los productos en el mínimo o por debajo, con el faltante para llegar al mínimo">Exportar lista de reposición</button>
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
