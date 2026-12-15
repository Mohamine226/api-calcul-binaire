
from pydantic import BaseModel


class ConvertionIn(BaseModel):
    nombre: float
    carracter: str

class ConvertionOut(ConvertionIn):
    resultat: float

class AddIn(BaseModel):
    nombre1: float
    nombre2: float
    carracter: str


class AddOut(AddIn):
    resultat: float
