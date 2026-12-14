from app.services.pokeapi import buscar_pokemon, extrair_dados_pokemon
from app.services.pokemon_service import salvar_pokemon
from app.database import SessionLocal

dados_brutos = buscar_pokemon("pikachu")

if dados_brutos:
    dados = extrair_dados_pokemon(dados_brutos)

    db = SessionLocal()

    try:
        pokemon = salvar_pokemon(db, dados)
        print(f"Pokémon {pokemon.name} salvo com sucesso!")

    finally:
        db.close()