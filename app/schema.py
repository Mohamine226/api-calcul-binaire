
from pydantic import BaseModel

# Mohamine GNAMBRE
class ConversionIn(BaseModel):
    nombre: float

class ConversionOut(ConversionIn):
    resultat: float

class ConvertionIn(BaseModel):
    nombre: float
    carracter: str

class ConvertionOut(ConvertionIn):
    resultat: float

class CalculIn(BaseModel):
    nombre1: float
    nombre2: float


class CalculOut(CalculIn):
    resultat: float

# Mohamine GNAMBRE
