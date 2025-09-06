from django.shortcuts import get_object_or_404, render
from .models import Pokemon
from .forms import PokemonForm
# Create your views here.

def pokemon_list(request):
    pokemons = Pokemon.objects.all()
    return render(request, 'Pokemons/pokemon_list.html', {'pokemons': pokemons})

def detalle_pokemon(request, id):
    pokemon = Pokemon.objects.get(id=id)
    return render(request, "Pokemons/pokemon_details.html", {"Pokemons": pokemon})

def crear_pokemon(request):
    if request.method == 'POST':
        form = PokemonForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'Pokemons/pokemon_list.html', {'pokemons': Pokemon.objects.all()})
    else:
        form = PokemonForm()
    return render(request, 'Pokemons/pokemon_form.html', {'form': form})

def pokemon_modal(request, id):
    
    pokemon = get_object_or_404(Pokemon, id=id)
    return render(request, 'pokemons/_pokemon_modal_body.html', {'pokemon': pokemon})