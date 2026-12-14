from fastapi import FastAPI, Depends, HTTPException
from app.database import engine,Base
from app import models
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Pokemon, PokemonCreate
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

from sqlalchemy import text

@app.get("/")
def home():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"message": "Conexão com PostgreSQL funcionou!"}

@app.get("/pokemon")
def listar_pokemons(page : int= 1, size: int= 10, db: Session = Depends(get_db)):
    if page < 1 or size < 1:
        raise HTTPException(
            status_code=400,
            detail="Page e size devem ser maiores que 0"
        )
    skip = (page - 1)* size

    pokemons = (
        db.query(Pokemon)
        .order_by(Pokemon.id)
        .offset(skip)
        .limit(size)
        .all()
    )
    return pokemons

@app.get("/pokemon/{pokemon_id}")
def buscar_pokemon(pokemon_id : int, db: Session = Depends(get_db)):
    pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon nao encontrado.")

    return pokemon

@app.post("/pokemon/adicionar")
def adiciona_pokemon(dados :PokemonCreate ,db: Session=Depends(get_db)):
    pokemon = Pokemon(**dados.model_dump())

    pokemon_existe = db.query(Pokemon).filter(Pokemon.id == dados.id).first()

    if pokemon_existe is not None:
        raise HTTPException(status_code=409,detail="Pokemon ja cadastrado.")
    
    db.add(pokemon)
    db.commit()
    db.refresh(pokemon)

    return pokemon

@app.put("/pokemon/atualiza/{pokemon_id}")
def atualiza_pokemon(dados:PokemonCreate ,pokemon_id: int, db: Session = Depends(get_db)):

    atualizar = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

    if atualizar is None:
        raise HTTPException(status_code=404,detail="Esse Pokemon nao esta cadastrado.")
    
    for campo,valor in dados.model_dump().items():
        if campo != "id":
            setattr(atualizar, campo, valor)

    db.commit()
    db.refresh(atualizar)
    return atualizar

@app.delete("/pokemon/deleta/{pokemon_id}")
def deletar(pokemon_id: int, db: Session = Depends(get_db)):
    pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon nao encontrado.")
    db.delete(pokemon)
    db.commit()
    return{"message":"Pokemon deletado com sucesso!"}
