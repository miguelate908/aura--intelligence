// Google Analytics 4. Solo se carga si:
//  1. el build tiene VITE_GA_MEASUREMENT_ID (p. ej. G-ABC123XYZ), y
//  2. el visitante acepta la medición en el aviso.
// Sin ID no aparece ningún aviso ni se carga nada de Google.
import { useEffect, useState } from "react";
import { Link, useLocation } from "react-router-dom";
import "./landing-extra.css";

const RAW_ID = (import.meta.env.VITE_GA_MEASUREMENT_ID ?? "").trim();
export const GA_ID = /^G-[A-Z0-9]+$/.test(RAW_ID) ? RAW_ID : "";
const KEY = "edith-analytics-consent";
type Consent = "granted" | "denied" | null;

declare global {
  interface Window { dataLayer?: unknown[]; gtag?: (...args: unknown[]) => void }
}

function readConsent(): Consent {
  try { const v = localStorage.getItem(KEY); return v === "granted" || v === "denied" ? v : null; } catch { return null; }
}

function loadGa() {
  if (!GA_ID || window.gtag) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function gtag() { window.dataLayer!.push(arguments); };
  window.gtag("js", new Date());
  // Las páginas vistas se envían a mano al cambiar de ruta (es una SPA).
  window.gtag("config", GA_ID, { send_page_view: false });
  const s = document.createElement("script");
  s.async = true;
  s.src = `https://www.googletagmanager.com/gtag/js?id=${GA_ID}`;
  document.head.appendChild(s);
}

/** Permite que el visitante vuelva a decidir (enlace en la política de privacidad). */
export function resetAnalyticsConsent() {
  try { localStorage.removeItem(KEY); } catch { /* sin almacenamiento */ }
  window.location.reload();
}

export function Analytics() {
  const [consent, setConsent] = useState<Consent>(readConsent);
  const location = useLocation();

  useEffect(() => { if (consent === "granted") loadGa(); }, [consent]);

  useEffect(() => {
    if (consent !== "granted" || !window.gtag) return;
    window.gtag("event", "page_view", {
      page_path: location.pathname,
      page_location: window.location.origin + location.pathname,
      page_title: document.title,
    });
  }, [consent, location.pathname]);

  if (!GA_ID || consent !== null) return null;

  const decide = (v: "granted" | "denied") => {
    try { localStorage.setItem(KEY, v); } catch { /* sin almacenamiento */ }
    setConsent(v);
  };

  return (
    <div className="x-cookie" role="dialog" aria-live="polite" aria-label="Medición del sitio">
      <p>Usamos Google Analytics para saber cómo se usa el sitio, solo si lo aceptas. <Link to="/privacidad">Más información</Link>.</p>
      <div className="x-cookie-actions">
        <button className="button button-secondary" type="button" onClick={() => decide("denied")}>Rechazar</button>
        <button className="button button-primary" type="button" onClick={() => decide("granted")}>Aceptar</button>
      </div>
    </div>
  );
}
