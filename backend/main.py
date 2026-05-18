import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


SERVICE_NAME = os.getenv("SERVICE_NAME", "pedidos-service")


app = FastAPI(
    title="Modulo de Pedidos - Portal B2B",
    description="Microsservico backend responsavel por responder as requisicoes do modulo de pedidos.",
    version="0.1.0",
    root_path="/api/pedidos",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "service": SERVICE_NAME,
        "status": "ok",
    }


@app.get("/ping")
def ping():
    return {"message": "pong"}


@app.get("/health")
def health():
    return {
        "service": SERVICE_NAME,
        "status": "ok",
    }
