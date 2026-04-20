
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return open("index.html").read()

@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}
