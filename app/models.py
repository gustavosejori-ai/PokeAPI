from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import JSON
from app.database import Base

from pydantic import BaseModel


class Pokemon(Base):
    __tablename__ = "pokemons"
    id= Column(Integer,primary_key=True, index=True)
    name= Column(String,nullable=False)
    height=Column(Integer,nullable=False)
    weight=Column(Integer,nullable=False)
    types=Column(JSON,nullable=False)
    sprites=Column(JSON,nullable=False)

class PokemonCreate(BaseModel):
    id : int
    name : str
    height : int
    weight : int
    types : list[str]
    sprites : dict