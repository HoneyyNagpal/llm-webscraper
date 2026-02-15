from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from bs4 import BeautifulSoup
import requests

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def extract_sections(text):
    # Dummy logic for sections
    paragraphs = text.split('\n')
    return {
        "Introduction": ' '.join(paragraphs[:3]),
        "Main Content": ' '.join(paragraphs[3:6]),
        "Conclusion": ' '.join(paragraphs[6:9])
    }

@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/summarize", response_class=HTMLResponse)
async def summarize(git request: Request, url: str = Form(...)):
    try:
        res = requests.get(url)
        soup = BeautifulSoup(res.text, 'html.parser')
        paragraphs = soup.find_all('p')
        text = "\n".join(p.get_text() for p in paragraphs if p.get_text().strip())
        sections = extract_sections(text)

        return templates.TemplateResponse("index.html", {
            "request": request,
            "sections": sections,
            "url": url
        })
    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": str(e)
        })
