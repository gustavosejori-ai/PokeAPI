from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import JSON
from app.database import Base

from pydantic import BaseModel, field_validator,ConfigDict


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

    @field_validator("name")
    @classmethod
    def validar_nome(cls, valor):
        if not valor.strip():
            raise ValueError("O nome do Pokemon nao pode estar vazio.")

        return valor.strip()

    @field_validator("height")
    @classmethod
    def validar_altura(cls, valor):
        if valor <= 0:
            raise ValueError("A altura do Pokemon deve ser maior que zero.")
        return valor

    
    @field_validator("weight")
    @classmethod
    def validar_peso(cls, valor):
        if valor <= 0:
            raise ValueError("O peso do Pokemon deve ser maior que zero.")
        return valor

class PokemonResponse(BaseModel):
    id: int
    name: str
    height: int
    weight: int
    types: list[str]
    sprites: dict

    model_config = ConfigDict(from_attributes=True)

class PokemonDeleteResponse(BaseModel):
    message: str