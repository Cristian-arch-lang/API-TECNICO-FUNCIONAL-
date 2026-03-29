from fastapi import FastAPI
from app.routes import citas

app = FastAPI(title="API de Citas Médicas")

app.include_router(citas.router)
