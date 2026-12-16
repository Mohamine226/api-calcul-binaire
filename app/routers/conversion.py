from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.bit import nombre_bit, bit_nombre
from app.schema import ConversionIn, ConversionOut
from app.database import get_db
from app.models import Conversion

router = APIRouter( prefix="/conversion",tags=["Conversion"])
# Mohamine GNAMBRE

@router.post("/binaire", response_model=ConversionOut)
async def nombre_en_binaire(data: ConversionIn, db: AsyncSession = Depends(get_db)):
    # Effectuer la conversion
    result = nombre_bit(data.nombre)
    # Créer une nouvelle opération
    conversion = Conversion(
        nombre=str(data.nombre),
        base_source=10,
        base_cible=2,
        resultat=str(result)
    )
    # Enregistrer dans SQLite
    db.add(conversion)
    await db.commit()
    await db.refresh(conversion)

    # Retourner le résultat
    return ConversionOut(nombre=data.nombre,resultat=result)

# Mohamine GNAMBRE
@router.post("/nombre", response_model=ConversionOut)
async def binaire_en_nombre(data: ConversionIn, db: AsyncSession = Depends(get_db)):
    result = bit_nombre(data.nombre)
    conversion = Conversion(
        nombre= str(data.nombre),
        base_source= 2,
        base_cible= 10,
        resultat= str(result)
    )
    db.add(conversion)
    await db.commit()
    await db.refresh(conversion)

    return ConversionOut(nombre=data.nombre, resultat=result)
# Mohamine GNAMBRE