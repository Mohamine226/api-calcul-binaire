
from fastapi import APIRouter, HTTPException
from app.bit import addition_bit, soutration_bit, multiplication_bit, division_bit, nombre_bit, bit_nombre
from app.schema import AddIn, AddOut, ConvertionIn, ConvertionOut

router = APIRouter(
    prefix="/binaire",
    tags=["Binaire"]
)

@router.post("/convertion", response_model=ConvertionOut)
async def convertion(data: ConvertionIn):
    if data.carracter == "b":
        result = nombre_bit(data.nombre)
    elif data.carracter == 'n':
        result = bit_nombre(data.nombre)
    else:
        raise HTTPException(
            status_code=400,
            detail="Operateur non reconnu"
        )
    return ConvertionOut(
        nombre=data.nombre,
        carracter=data.carracter,
        resultat=result
    )

@router.post("/calcul", response_model=AddOut)
async def calcul(data: AddIn):

    if data.carracter == "+":
        result = addition_bit(data.nombre1, data.nombre2)
    elif data.carracter == "-":
        result = soutration_bit(data.nombre1, data.nombre2)
    elif data.carracter == "*":
        result = multiplication_bit(data.nombre1, data.nombre2)
    elif data.carracter == "/":
        if data.nombre2 == 0:
            raise HTTPException(
                status_code=400,
                detail="Division par zéro impossible"
            )
        result = division_bit(data.nombre1, data.nombre2)
    else:
        raise HTTPException(
            status_code=400,
            detail="Opérateur non reconnu"
        )

    return AddOut(
        nombre1=data.nombre1,
        nombre2=data.nombre2,
        carracter=data.carracter,
        resultat=result
    )
