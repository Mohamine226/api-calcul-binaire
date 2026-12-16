from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.bit import multiplication_bit, division_bit, addition_bit, soutration_bit
from app.schema import CalculIn, CalculOut
from app.database import get_db
from app.models import Calcul
# Mohamine GNAMBRE

router = APIRouter(prefix="/calcul", tags=["Calcul"])
# Mohamine GNAMBRE

@router.post("/addition", response_model=CalculOut)
async def Addition(data: CalculIn, db: AsyncSession=Depends(get_db)):
    result = addition_bit(data.nombre1,data.nombre2)
    calcul = Calcul(
        nombre1= str(data.nombre1),
        nombre2= str(data.nombre2),
        operateur= "+",
        resultat= result
    )
    db.add(calcul)
    await db.commit()
    await db.refresh(calcul)

    return CalculOut(nombre1=data.nombre1, nombre2=data.nombre2, resultat= result)

@router.post("/soustraction", response_model=CalculOut)
async def Soustraction(data: CalculIn, db: AsyncSession=Depends(get_db)):
    result = soutration_bit(data.nombre1,data.nombre2)
    calcul = Calcul(
        nombre1= str(data.nombre1),
        nombre2= str(data.nombre2),
        operateur= "-",
        resultat= result
    )
    db.add(calcul)
    await db.commit()
    await db.refresh(calcul)

    return CalculOut(nombre1=data.nombre1, nombre2=data.nombre2, resultat= result)

@router.post("/multiplication", response_model=CalculOut)
async def Multiplication(data: CalculIn, db: AsyncSession=Depends(get_db)):
    result = multiplication_bit(data.nombre1,data.nombre2)
    calcul = Calcul(
        nombre1= str(data.nombre1),
        nombre2= str(data.nombre2),
        operateur= "*",
        resultat= result
    )
    db.add(calcul)
    await db.commit()
    await db.refresh(calcul)

    return CalculOut(nombre1=data.nombre1, nombre2=data.nombre2, resultat= result)

@router.post("/division", response_model=CalculOut)
async def Division(data: CalculIn, db: AsyncSession=Depends(get_db)):
    if data.nombre2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division par zéro impossible"
        )

    result = division_bit(data.nombre1,data.nombre2)
    calcul = Calcul(
        nombre1= str(data.nombre1),
        nombre2= str(data.nombre2),
        operateur= "/",
        resultat= result
    )
    db.add(calcul)
    await db.commit()
    await db.refresh(calcul)

    return CalculOut(nombre1=data.nombre1, nombre2=data.nombre2, resultat= result)
# Mohamine GNAMBRE