from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database import create_tables, close_database
from app.routers import conversion, historique, calcul

# Mohamine GNAMBRE
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialisation de la base de données
    await create_tables()

    yield

    # Fermeture de la connexion à la base de données
    await close_database()
# Mohamine GNAMBRE

app = FastAPI(
    title="API Calcul et Conversion",
    description="API de calculs arithmétiques et de conversion binaire",
    version="1.0.0",
    lifespan=lifespan
)

# Mohamine GNAMBRE
app.include_router(conversion.router)
app.include_router(calcul.router)
app.include_router(historique.router)

@app.get("/")
def accueil():
    return {
        "message": "Bienvenue sur mon serveur FastAPI",
        "statut": "Serveur opérationnel"
    }


@app.get("/bonjour")
def bonjour():
    return {"message": "Bonjour ! Mon API fonctionne."}