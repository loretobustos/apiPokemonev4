from django.contrib import admin
from django.urls import path
from pokemon_app.views import obtener_pokemon, visor_pokemon

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/pokemon/<str:nombre_o_id>/", obtener_pokemon, name="obtener-pokemon"),
    path("visor/", visor_pokemon, name="visor-pokemon"),
]