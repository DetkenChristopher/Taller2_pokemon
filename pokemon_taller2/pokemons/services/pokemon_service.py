import requests
from pokemons.models import Pokemon

API_URL = "https://pokeapi.co/api/v2/pokemon/"

def get_pokemon_list(limit=20):
    response = requests.get(f"{API_URL}?limit={limit}")
    if response.status_code != 200:
        print(f"Error fetching data from API: {response.status_code}")
        return []
    return response.json().get("results", [])

def load_pokemons(n=100):
    if Pokemon.objects.count():
        return "Pokemons ya cargados"

    pokemons = get_pokemon_list(n)
    for p in pokemons:
        
        detail = requests.get(p["url"]).json()
        
        Pokemon.objects.create(
            id=detail["id"],
            name=detail["name"],
            height=detail["height"],
            weight=detail["weight"],
            image_url=detail["sprites"]["front_default"],
            types=",".join([t["type"]["name"] for t in detail["types"]])
        )
    return f"{len(pokemons)} Pokemons cargados exitosamente"
