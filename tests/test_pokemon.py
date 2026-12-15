import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db
from app.models import Pokemon
SQLALCHEMY_DATABSE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABSE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autoflush=False,
    autocommit= False,
    bind=engine
)
Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

def test_listar_pokemons():
    response = client.get("/pokemon")

    assert response.status_code == 200
    assert response.json() == []

def test_listar_pokemons_com_dados():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["eletric"],
        sprites={
            "front_default": "pikachu.png",
            "back_default": "pikachu-back.png"
        }
    )

    db.add(pokemon)
    db.commit()
    db.close()

    response = client.get("/pokemon")
    assert response.status_code == 200
    assert len(response.json()) ==1
    assert response.json()[0]["name"] == "pikachu"

def test_paginacao_pokemon():
    db = TestingSessionLocal()

    for i in range(1,6):
        pokemon = Pokemon(
            id=i,
            name=f"pokemon-{i}",
            height=10,
            weight=100,
            types=["normal"],
            sprites={
                "front_default": None,
                "back_default": None
            }
        )
        db.add(pokemon)
    db.commit()
    db.close()

    response = client.get("/pokemon?page=1&size=2")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["id"] == 1
    assert response.json()[1]["id"] == 2

def test_buscar_pokemon_id():
    db = TestingSessionLocal()

    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={
            "front_default": "pikachu.png",
            "back_default": "pikachu-back.png"
        }
    )
    db.add(pokemon)
    db.commit()
    db.close()

    response = client.get("/pokemon/25")
    assert response.status_code == 200
    assert response.json()["id"] ==25
    assert response.json()["name"] == "pikachu"

def test_buscar_pokemon_nao_encontrado():
    response = client.get("/pokemon/30")
    assert response.status_code == 404
    assert response.json()["detail"] =="Pokemon nao encontrado."

def test_paginacao_com_valor_invalido():
    response = client.get("/pokemon?page=0&size=10")
    assert response.json()["detail"] == "Page e size devem ser maiores que 0"
    assert response.status_code == 400

def test_paginacao_com_size_invalido():
    response = client.get("/pokemon?page=1&size=0")

    assert response.status_code == 400

def test_cadastrar_pokemon():
    dados = {
         "id": 150,
        "name": "mewtwo",
        "height": 20,
        "weight": 1220,
        "types": ["psychic"],
        "sprites": {
            "front_default": "mewtwo.png",
            "back_default": "mewtwo-back.png"
        }
    }
    response = client.post("/pokemon/adicionar", json = dados)
    assert response.status_code == 200
    assert response.json()["name"] == "mewtwo"
    assert response.json()["id"] == 150

def test_cadastrar_id_duplicado():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=150,
        name="mewtwo",
        height=20,
        weight=1220,
        types=["psychic"],
        sprites={
            "front_default": "mewtwo.png",
            "back_default": "mewtwo-back.png"
        }
    )
    db.add(pokemon)
    db.commit()
    db.close()

    dados = {
        "id": 150,
        "name": "mewtwo",
        "height": 20,
        "weight": 1220,
        "types": ["psychic"],
        "sprites": {
            "front_default": "mewtwo.png",
            "back_default": "mewtwo-back.png"
        }
    }
    response = client.post("/pokemon/adicionar", json=dados)
    assert response.status_code == 409

def test_atualizar_pokemon():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={
            "front_default": "pikachu.png",
            "back_default": "pikachu-back.png"
        }
    )
    db.add(pokemon)
    db.commit()
    db.close()

    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 65,
        "types": ["electric"],
        "sprites": {
            "front_default": "pikachu.png",
            "back_default": "pikachu-back.png"
    }
}
    response = client.put("/pokemon/atualiza/25", json = dados)
    assert response.status_code == 200
    assert response.json()["name"] == "pikachu"
    assert response.json()["weight"] == 65

def test_atualiza_pokemon_inexistente():
    dados = {
        "id" : 150,
        "name" : "mewtwo",
        "height": 100,
        "weight": 150,
        "types": ["psychic"],
        "sprites": {
            "front_default": "mewtwo.png",
            "back_default": "mewtwo-back.png"
        }
    }
    response = client.put("/pokemon/atualiza/150", json = dados)
    assert response.status_code == 404
    assert response.json()["detail"] == "Esse Pokemon nao esta cadastrado."

def test_deleta_pokemon():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={
            "front_default": "pikachu.png",
            "back_default": "pikachu-back.png"
        }
    )
    db.add(pokemon)
    db.commit()
    db.close()
    response = client.delete("/pokemon/deleta/25")
    assert response.status_code == 200
    response2 = client.get("/pokemon/25")
    assert response2.status_code == 404

def test_deleta_pokemon_inexistente():
    response = client.delete("/pokemon/deleta/150")

    assert response.status_code == 404
    assert response.json()["detail"] == "Pokemon nao encontrado."

def test_cadastrar_com_nome_vazio():
    dados = {
        "id": 999,
        "name": "   ",
        "height": 10,
        "weight": 100,
        "types": ["normal"],
        "sprites": {}
    }
    response = client.post("/pokemon/adicionar", json = dados)

    assert response.status_code == 422

    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 999).first()
    db.close()
    
    assert pokemon is None

def test_cadastrar_com_altura_invalida():
    dados = {
        "id": 999,
        "name": "teste",
        "height": -10,
        "weight": 100,
        "types": ["normal"],
        "sprites": {}
    }
    response = client.post("/pokemon/adicionar", json=dados)
    assert response.status_code == 422
    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 999).first()
    db.close()
    assert pokemon is None

def test_cadastrar_com_peso_invalido():
    dados = {
        "id": 999,
        "name": "teste",
        "height": 100,
        "weight": -10,
        "types": ["normal"],
        "sprites": {}
    }
    response = client.post("pokemon/adicionar", json=dados)
    assert response.status_code == 422
    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 999).first()
    db.close()
    assert pokemon is None

def test_atualizar_pokemon_nome_vazio():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={}
    )
    db.add(pokemon)
    db.commit()
    db.close()

    dados = {
        "id": 25,
        "name": "   ",
        "height": 4,
        "weight": 60,
        "types": ["electric"],
        "sprites": {}
    }

    response = client.put("/pokemon/atualiza/25", json=dados)

    assert response.status_code == 422

    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 25).first()
    db.close()
    assert pokemon.name == "pikachu"

def test_atualizar_pokemon_altura_invalida():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={}
    )
    db.add(pokemon)
    db.commit()
    db.close()

    dados = {
        "id": 25,
        "name": "pikachu",
        "height": -10,
        "weight": 60,
        "types": ["electric"],
        "sprites": {}
    }

    response = client.put("/pokemon/atualiza/25", json=dados)

    assert response.status_code == 422

    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 25).first()
    db.close()

    assert pokemon.height == 4

def test_atualizar_pokemon_peso_invalido():
    db = TestingSessionLocal()
    pokemon = Pokemon(
        id=25,
        name="pikachu",
        height=4,
        weight=60,
        types=["electric"],
        sprites={}
    )
    db.add(pokemon)
    db.commit()
    db.close()

    dados = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": -100,
        "types": ["electric"],
        "sprites": {}
    }

    response = client.put("/pokemon/atualiza/25", json=dados)

    assert response.status_code == 422

    db = TestingSessionLocal()
    pokemon = db.query(Pokemon).filter(Pokemon.id == 25).first()
    db.close()

    assert pokemon.weight == 60