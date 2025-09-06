
from django.urls import path

from .views import *

urlpatterns = [
    path('', pokemon_list, name='pokemon_list'),
    path("pokemons/<int:id>/", detalle_pokemon, name="detalle_pokemon"),
    path('pokemons/nuevo/', crear_pokemon, name='crear_pokemon'),
    path('modal/<int:id>/', pokemon_modal, name='pokemon_modal'),
]