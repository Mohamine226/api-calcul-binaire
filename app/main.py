
from fastapi import FastAPI
from app import routes

app = FastAPI(
    title="API Calcul et Conversion",
    description="API de calculs arithmétiques et de conversion binaire",
    version="1.0.0"
)

app.include_router(routes.router)

@app.get("/")
def accueil():
    return {
        "message": "Bienvenue sur mon serveur FastAPI",
        "statut": "Serveur opérationnel"
    }

@app.get("/bonjour")
def bonjour():
    return {"message": "Bonjour ! Mon API fonctionne."}
