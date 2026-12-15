from fastapi import FastAPI, Depends, HTTPException, Body
from app.database import engine, Base, get_db
from app.models import (
    Pokemon,
    PokemonCreate,
    PokemonResponse,
    PokemonDeleteResponse
)
from sqlalchemy.orm import Session
from sqlalchemy import text
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="PokeAPI",
    description="API para consultar, cadastrar, atualizar e excluir Pokémon.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"message": "Conexão com PostgreSQL funcionou!"}


@app.get(
    "/pokemon",
    response_model=list[PokemonResponse],
    summary="Listar Pokémon",
    description="Retorna uma lista de Pokémon cadastrados, com suporte à paginação.",
    responses={
        400: {
            "description": "Valores de página ou tamanho inválidos.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Page e size devem ser maiores que 0"
                    }
                }
            }
        }
    },
    tags=["Pokémon"]
)
def listar_pokemons(
    page: int = 1,
    size: int = 10,
    db: Session = Depends(get_db)
):
    if page < 1 or size < 1:
        raise HTTPException(
            status_code=400,
            detail="Page e size devem ser maiores que 0"
        )

    skip = (page - 1) * size

    pokemons = (
        db.query(Pokemon)
        .order_by(Pokemon.id)
        .offset(skip)
        .limit(size)
        .all()
    )

    return pokemons


@app.get(
    "/pokemon/{pokemon_id}",
    response_model=PokemonResponse,
    summary="Buscar Pokémon por ID",
    description="Busca e retorna um Pokémon específico utilizando seu ID.",
    responses={
        404: {
            "description": "Pokémon não encontrado.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Pokemon nao encontrado."
                    }
                }
            }
        }
    },
    tags=["Pokémon"]
)
def buscar_pokemon(
    pokemon_id: int,
    db: Session = Depends(get_db)
):
    pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

    if pokemon is None:
        raise HTTPException(
            status_code=404,
            detail="Pokemon nao encontrado."
        )

    return pokemon


@app.post(
    "/pokemon/adicionar",
    response_model=PokemonResponse,
    summary="Cadastrar Pokémon",
    description="Cadastra um novo Pokémon no banco de dados. Não permite IDs duplicados.",
    responses={
        409: {
            "description": "Já existe um Pokémon cadastrado com esse ID.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Pokemon ja cadastrado."
                    }
                }
            }
        }
    },
    tags=["Pokémon"]
)
def adiciona_pokemon(
    dados: PokemonCreate = Body(
        ...,
        openapi_examples={
            "pikachu": {
                "summary": "Exemplo de cadastro",
                "description": "Exemplo de cadastro do Pikachu.",
                "value": {
                    "id": 25,
                    "name": "pikachu",
                    "height": 4,
                    "weight": 60,
                    "types": ["electric"],
                    "sprites": {
                        "front_default": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"
                    }
                }
            }
        }
    ),
    db: Session = Depends(get_db)
):
    pokemon = Pokemon(**dados.model_dump())

    pokemon_existe = db.query(Pokemon).filter(Pokemon.id == dados.id).first()

    if pokemon_existe is not None:
        raise HTTPException(
            status_code=409,
            detail="Pokemon ja cadastrado."
        )

    db.add(pokemon)
    db.commit()
    db.refresh(pokemon)

    return pokemon


@app.put(
    "/pokemon/atualiza/{pokemon_id}",
    response_model=PokemonResponse,
    summary="Atualizar Pokémon",
    description="Atualiza os dados de um Pokémon existente. O ID informado na URL identifica o registro.",
    responses={
        404: {
            "description": "O Pokémon informado não está cadastrado.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Esse Pokemon nao esta cadastrado."
                    }
                }
            }
        }
    },
    tags=["Pokémon"]
)
def atualiza_pokemon(
    pokemon_id: int,
    dados: PokemonCreate = Body(
        ...,
        openapi_examples={
            "pikachu_atualizado": {
                "summary": "Exemplo de atualização",
                "description": "Exemplo de atualização dos dados do Pikachu.",
                "value": {
                    "id": 25,
                    "name": "pikachu",
                    "height": 4,
                    "weight": 60,
                    "types": ["electric"],
                    "sprites": {
                        "front_default": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"
                    }
                }
            }
        }
    ),
    db: Session = Depends(get_db)
):
    atualizar = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

    if atualizar is None:
        raise HTTPException(
            status_code=404,
            detail="Esse Pokemon nao esta cadastrado."
        )

    for campo, valor in dados.model_dump().items():
        if campo != "id":
            setattr(atualizar, campo, valor)

    db.commit()
    db.refresh(atualizar)

    return atualizar


@app.delete(
    "/pokemon/deleta/{pokemon_id}",
    response_model=PokemonDeleteResponse,
    summary="Excluir Pokémon",
    description="Exclui permanentemente um Pokémon do banco de dados utilizando seu ID.",
    responses={
        404: {
            "description": "Pokémon não encontrado para exclusão.",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Pokemon nao encontrado."
                    }
                }
            }
        }
    },
    tags=["Pokémon"]
)
def deletar(
    pokemon_id: int,
    db: Session = Depends(get_db)
):
    pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

    if pokemon is None:
        raise HTTPException(
            status_code=404,
            detail="Pokemon nao encontrado."
        )

    db.delete(pokemon)
    db.commit()

    return {"message": "Pokemon deletado com sucesso!"}
