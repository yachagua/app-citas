from fastapi import FastAPI
from .routers import citas

app = FastAPI(title="API de Citas Médicas")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "API de Citas activa"}

app.include_router(citas.router)