from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base

# Mohamine GNAMBRE
# URL de connexion à SQLite en mode asynchrone
DATABASE_URL = "sqlite+aiosqlite:///./binaire.db"

# Mohamine GNAMBRE
# Création du moteur asynchrone
engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

# Création des sessions asynchrones
SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Classe de base des modèles
Base = declarative_base()


# Fonction pour obtenir une session
async def get_db():
    async with SessionLocal() as db:
        yield db


# Création des tables
async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Mohamine GNAMBRE
# Fermeture du moteur
async def close_database():
    await engine.dispose()