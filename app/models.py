from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database import Base

# Mohamine GNAMBRE
class Conversion(Base):
    __tablename__ = "conversions"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    base_source = Column(Integer, nullable=False)
    base_cible = Column(Integer, nullable=False)
    resultat = Column(String, nullable=False)
    date_creation = Column( DateTime(timezone=True),server_default=func.now())

class Calcul(Base):
    __tablename__ = "calculs"

    id = Column(Integer, primary_key=True, index=True)
    nombre1 = Column(String, nullable=False)
    nombre2 = Column(String, nullable=False)
    operateur = Column(String, nullable=False)
    resultat = Column(String, nullable=False)
    date_creation = Column(DateTime(timezone=True),server_default=func.now())

# Mohamine GNAMBRE