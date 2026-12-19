import { FormEvent, useCallback, useEffect, useState } from "react";
import { api } from "../api";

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

export default function Inventory() {
  const [products, setProducts] = useState<Product[]>([]);
  const [warehouses, setWarehouses] = useState<Warehouse[]>([]);
  const [rows, setRows] = useState<Stock[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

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
      <div className="card tw">
        {loading ? <span className="mut">Cargando inventario…</span> : rows.length === 0 ? <span className="mut">Aún no hay existencias registradas.</span> : (
          <table>
            <thead><tr><th>Producto</th><th>Bodega</th><th>Existencias</th><th>Mínimo</th><th>Estado</th></tr></thead>
            <tbody>{rows.map((row) => (
              <tr key={row.id}>
                <td>{row.product_name}</td>
                <td>{row.warehouse_name}</td>
                <td>{row.quantity}</td>
                <td>{row.minimum_quantity}</td>
                <td className={row.quantity <= row.minimum_quantity ? "err" : "ok"}>{row.quantity <= row.minimum_quantity ? "Stock bajo" : "Disponible"}</td>
              </tr>
            ))}</tbody>
          </table>
        )}
      </div>
    </>
  );
}
