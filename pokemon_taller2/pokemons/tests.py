import time
from django.test import TestCase
from django.urls import reverse
from .models import Pokemon

class SmokeTests(TestCase):
    def setUp(self):
        self.pikachu = Pokemon.objects.create(
            name="Pikachu",
            height=40,
            weight=6,
            image_url="https://example.com/pikachu.png",
            types="Eléctrico"
        )

    def test_model_str(self):
        self.assertEqual(str(self.pikachu), "Pikachu")

    def test_list_status_200(self):
        resp = self.client.get(reverse("pokemon_list"))
        self.assertEqual(resp.status_code, 200)
        # Context de la lista
        self.assertIn("pokemons", resp.context)
        self.assertGreaterEqual(len(resp.context["pokemons"]), 1)

    def test_detail_status_200(self):
        resp = self.client.get(reverse("detalle_pokemon", args=[self.pikachu.id]))
        self.assertEqual(resp.status_code, 200)

    def test_modal_status_200(self):
        resp = self.client.get(reverse("pokemon_modal", args=[self.pikachu.id]))
        self.assertEqual(resp.status_code, 200)

    def test_modal_404_si_no_existe(self):
        resp = self.client.get(reverse("pokemon_modal", args=[999999]))
        self.assertEqual(resp.status_code, 404)


class CrudTests(TestCase):
    def setUp(self):
        self.base_count = Pokemon.objects.count()

    def test_crear_por_form_valido(self):
        resp = self.client.post(reverse("crear_pokemon"), {
            "name": "Bulbasaur",
            "height": "70",          # strings porque llegan de formulario
            "weight": "69",
            "image_url": "https://example.com/bulbasaur.png",
            "types": "Planta/Veneno",
        })
        # Tu vista vuelve a renderizar la lista (200), no redirige (302). Aceptamos ambos.
        self.assertIn(resp.status_code, [200, 302])
        self.assertTrue(Pokemon.objects.filter(name="Bulbasaur").exists())

    def test_crear_por_form_invalido(self):
        # Falta image_url y types → debe ser inválido y NO crear
        resp = self.client.post(reverse("crear_pokemon"), {
            "name": "Charmander",
            "height": "60",
            "weight": "85",
            # "image_url": ...
            # "types": ...
        })
        self.assertEqual(resp.status_code, 200)  # se re-renderiza el form
        self.assertFalse(Pokemon.objects.filter(name="Charmander").exists())


class PerformanceTests(TestCase):
    """Ajusta estos umbrales según tu máquina."""
    MAX_LIST_MS = 600
    MAX_DETAIL_MS = 400
    MAX_CREATE_MS = 500

    def setUp(self):
        for i in range(30):
            Pokemon.objects.create(
                name=f"poke{i}",
                height=30 + i,
                weight=5 + i,
                image_url=f"https://example.com/poke{i}.png",
                types="Normal"
            )

    def test_tiempo_listado(self):
        t0 = time.perf_counter()
        resp = self.client.get(reverse("pokemon_list"))
        dt = (time.perf_counter() - t0) * 1000
        self.assertEqual(resp.status_code, 200)
        self.assertLess(dt, self.MAX_LIST_MS, f"Listado tardó {dt:.2f} ms")
        print(f"[Perf] pokemon_list: {dt:.2f} ms")

    def test_tiempo_detalle(self):
        any_poke = Pokemon.objects.first()
        t0 = time.perf_counter()
        resp = self.client.get(reverse("detalle_pokemon", args=[any_poke.id]))
        dt = (time.perf_counter() - t0) * 1000
        self.assertEqual(resp.status_code, 200)
        self.assertLess(dt, self.MAX_DETAIL_MS, f"Detalle tardó {dt:.2f} ms")
        print(f"[Perf] detalle_pokemon: {dt:.2f} ms")

    def test_tiempo_creacion(self):
        t0 = time.perf_counter()
        resp = self.client.post(reverse("crear_pokemon"), {
            "name": "Eevee",
            "height": "30",
            "weight": "65",
            "image_url": "https://example.com/eevee.png",
            "types": "Normal"
        })
        dt = (time.perf_counter() - t0) * 1000
        self.assertIn(resp.status_code, [200, 302])
        self.assertTrue(Pokemon.objects.filter(name="Eevee").exists())
        self.assertLess(dt, self.MAX_CREATE_MS, f"Crear tardó {dt:.2f} ms")
        print(f"[Perf] crear_pokemon: {dt:.2f} ms")