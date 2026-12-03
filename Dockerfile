# 1) Compila el sitio (React + Vite)
FROM node:22-alpine AS web
WORKDIR /web
COPY frontend/package*.json ./
RUN if [ -f package-lock.json ]; then npm ci; else npm install; fi
COPY frontend/ ./
# ID de medición de Google Analytics 4 (G-...). Vacío = sin Analytics. Ver docs/DESPLIEGUE.md, sección 7.
ARG VITE_GA_MEASUREMENT_ID=""
ENV VITE_GA_MEASUREMENT_ID=$VITE_GA_MEASUREMENT_ID
RUN npm run build

# 2) API FastAPI + sitio compilado en un solo servidor
FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /srv/backend
COPY backend/requirements.txt ./
ENV PATH="/opt/venv/bin:$PATH"
RUN python -m venv /opt/venv && python -m pip install --no-cache-dir -r requirements.txt
COPY backend/ ./
# vite.config.ts compila en ../backend/static, que en esta etapa es /backend/static.
# main.py sirve el sitio desde backend/static, que no se guarda en git ni entra al contexto (.dockerignore).
COPY --from=web /backend/static ./static
RUN useradd -m app && chown -R app /srv
USER app
EXPOSE 8000
# --proxy-headers: toma la IP real del visitante que reenvía Caddy (para el límite de envíos)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips=*"]
