from django.test import TestCase
from django.urls import reverse

from catalogo.models import Producto

from .models import Testimonio


class GuiaTallasTests(TestCase):
    def test_tabla_de_tallas_colombianas(self):
        respuesta = self.client.get(reverse("paginas:guia_tallas"))
        self.assertContains(respuesta, "Tallas de calzado de dama (Colombia)")
        self.assertContains(respuesta, '<th scope="row">34</th>')
        self.assertContains(respuesta, '<th scope="row">41</th>')
        self.assertContains(respuesta, "24,3 cm")


class TestimoniosTests(TestCase):
    def test_sin_testimonios_no_se_muestra_la_seccion(self):
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertNotContains(respuesta, 'id="testimonios"')

    def test_solo_se_muestran_los_publicados(self):
        producto = Producto.objects.get(slug="aretes-flor-roja")
        Testimonio.objects.create(nombre="Laura M.", ciudad="Bucaramanga", texto="Me encantaron", producto=producto)
        Testimonio.objects.create(nombre="Oculta", texto="No debe salir", publicado=False)
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(respuesta, "Me encantaron")
        self.assertContains(respuesta, producto.get_absolute_url())
        self.assertNotContains(respuesta, "No debe salir")
