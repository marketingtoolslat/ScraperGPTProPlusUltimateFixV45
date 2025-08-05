# ScraperGPTProPlusUltimateFixV45

Aplicación FastAPI lista para desplegar en Render.

## 🚀 Despliegue en Render
- **Python Version:** 3.11
- **Build Command:**
```bash
pip install -r requirements.txt
```
- **Start Command:**
```bash
uvicorn app:app --host 0.0.0.0 --port 10000
```

## 📌 Uso
1. Subir a GitHub o cargar ZIP en Render.
2. Enviar POST a `/scrape` con campo `url` para extraer título de la página.

Ejemplo con `curl`:
```bash
curl -X POST -F "url=https://www.example.com" https://TU_RENDER_URL/scrape
```
