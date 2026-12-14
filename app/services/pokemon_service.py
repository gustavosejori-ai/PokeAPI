from sqlalchemy.orm import Session

from app.services.pokeapi import buscar_pokemon, extrair_dados_pokemon
from app.models import Pokemon

def salvar_pokemon(db: Session, dados: dict):
    try:
        pokemon = Pokemon(**dados)

        db.add(pokemon)
        db.commit()
        db.refresh(pokemon)

        return pokemon

    except Exception:
        db.rollback()
        raise

def importar_pokemon(db: Session, nome:str):
    dados_api = buscar_pokemon(nome)

    if dados_api is None:
        return None

    dados_filtrados = extrair_dados_pokemon(dados_api)

    pokemon_existente = (
        db.query(Pokemon).filter(Pokemon.id == dados_filtrados["id"]).first()
    )
    if pokemon_existente is not None:
        return pokemon_existente
    return salvar_pokemon(db,dados_filtrados)

def importar_primeira_geracao(db: Session):
    total_importados = 0
    for pokemon_id in range(1,152):
        pokemon = importar_pokemon(db, str(pokemon_id))

        if pokemon is not None:
            total_importados += 1

    return total_importados