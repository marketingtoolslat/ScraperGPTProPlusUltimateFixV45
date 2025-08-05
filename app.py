from fastapi import FastAPI, Form
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ScraperGPT Pro Plus Ultimate Fix V45 activo"}

@app.post("/scrape")
def scrape(url: str = Form(...)):
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string if soup.title else "Sin título"
        return {"status": "success", "title": title}
    except Exception as e:
        return {"status": "error", "message": str(e)}
