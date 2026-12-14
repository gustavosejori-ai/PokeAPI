import httpx

def buscar_pokemon(nome:str):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome}"
    try:    
        response = httpx.get(url, timeout=10)

        if response.status_code == 404:
            return None
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print("Tempo limite excedido ao consultar PokeAPI.")
        return None
    
    except httpx.HTTPError as erro:
        print(f"Erro ao consultar a PokeAPI: {erro}")
        return None

    except ValueError:
        print("A PokeAPI retornou um JSON inválido.")
        return None
    
def extrair_dados_pokemon(dados: dict):
    return {
        "id" : dados["id"],
        "name" : dados["name"],
        "height": dados["height"],
        "weight": dados["weight"],
        "types": [
            tipo["type"]["name"]
            for tipo in dados["types"]
        ],
        "sprites" : {
            "front_default" : dados["sprites"]["front_default"],
            "back_default" : dados["sprites"]["back_default"]
        }
    }