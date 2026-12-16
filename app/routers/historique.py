from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Conversion, Calcul

router = APIRouter(
    prefix="/historique",
    tags=["Historique"]
)

# Mohamine GNAMBRE

@router.get("/conversion")
async def historique(db: AsyncSession = Depends(get_db)):
    # Récupérer toutes les conversions
    query = select(Conversion).order_by(Conversion.id.desc())
    result = await db.execute(query)
    conversions = result.scalars().all()
    return conversions

@router.get("/calcul")
async def historique(db: AsyncSession = Depends(get_db)):
    # Récupérer toutes les conversions
    query = select(Calcul).order_by(Calcul.id.desc())
    result = await db.execute(query)
    calcul = result.scalars().all()
    return calcul

# Mohamine GNAMBRE