from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
src = Jinja2Templates(directory="src")

@app.get("/")
def index(request: Request):
    return src.TemplateResponse(request=request, name="index.html")