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


class TiendaFisicaTests(TestCase):
    def test_inicio_muestra_direccion_y_mapa(self):
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(respuesta, 'id="visitanos"')
        self.assertContains(respuesta, "Calle 51 # 15-90")
        self.assertContains(respuesta, "Barrio San Miguel")
        self.assertContains(respuesta, "https://www.google.com/maps?q=Calle%2051%20%23%2015-90")
        self.assertContains(respuesta, "https://www.google.com/maps/dir/?api=1&amp;destination=")
        self.assertContains(respuesta, '"@type": "Store"')
        self.assertContains(respuesta, "img/tienda-villart.webp")

    def test_horario_visible_y_para_google(self):
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(respuesta, "<dt>Lunes a viernes</dt>")
        self.assertContains(respuesta, "9:00 a. m. a 6:00 p. m. · jornada continua")
        self.assertContains(respuesta, "<dt>Sábados</dt>")
        self.assertContains(respuesta, "9:00 a. m. a 2:00 p. m.")
        # El bloque para Google debe ser JSON válido y traer los dos horarios.
        import json
        import re
        bloque = re.search(r'<script type="application/ld\+json">(.*?)</script>', respuesta.content.decode(), re.S)
        datos = json.loads(bloque.group(1))
        horarios = datos["openingHoursSpecification"]
        self.assertEqual(len(horarios), 2)
        self.assertEqual(horarios[0]["closes"], "18:00")
        self.assertEqual(horarios[1]["dayOfWeek"], ["Saturday"])

    def test_direccion_en_el_pie_de_todas_las_paginas(self):
        respuesta = self.client.get(reverse("paginas:guia_tallas"))
        self.assertContains(respuesta, "Calle 51 # 15-90, Barrio San Miguel")
        self.assertContains(respuesta, "#visitanos")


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
