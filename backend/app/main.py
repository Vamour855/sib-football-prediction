
from fastapi import FastAPI

app = FastAPI(
    title="SIB FOOTBALL PRÉDICTIONS V3",
    description="Plateforme professionnelle d'analyse et de prédiction football.",
    version="3.0.0"
)

@app.get("/")
def home():
    return {
        "application": "SIB FOOTBALL PRÉDICTIONS V3",
        "status": "online",
        "message": "Bienvenue sur SIB FOOTBALL PRÉDICTIONS"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
