import requests
from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def obtener_pokemon(request, nombre_o_id):
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre_o_id.lower().strip()}/"

    try:
        respuesta = requests.get(url, timeout=10)
    except requests.RequestException:
        return Response(
            {"error": "No se pudo conectar con PokéAPI."},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    if respuesta.status_code == 404:
        return Response(
            {"error": "Pokémon no encontrado en PokéAPI."},
            status=status.HTTP_404_NOT_FOUND,
        )

    if not respuesta.ok:
        return Response(
            {"error": "Error al consultar PokéAPI."},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    datos = respuesta.json()
    payload = {
        "id": datos.get("id"),
        "name": datos.get("name"),
        "height": datos.get("height"),
        "weight": datos.get("weight"),
        "types": [t["type"]["name"] for t in datos.get("types", [])],
        "abilities": [a["ability"]["name"] for a in datos.get("abilities", [])],
        "sprite": datos.get("sprites", {}).get("front_default"),
    }
    return Response(payload, status=status.HTTP_200_OK)


def visor_pokemon(request):
    return render(request, "pokemon_app/visor.html")