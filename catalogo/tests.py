from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Categoria, ImagenProducto, Producto
from .templatetags.villart import pesos


class CatalogoTests(TestCase):
    """Las colecciones y productos iniciales vienen de la migración 0002."""

    def test_inicio_muestra_colecciones(self):
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(respuesta, "Calzado")
        self.assertContains(respuesta, "Bolsos")

    def test_coleccion_con_subcategorias_y_productos(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["calzado"]))
        self.assertContains(respuesta, "Mocasines")
        self.assertContains(respuesta, "Tenis con mariposas")

    def test_subcategoria_filtra_productos(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["tenis"]))
        self.assertContains(respuesta, "Tenis con mariposas")
        self.assertNotContains(respuesta, "Baletas rojas con colibríes</h3>")

    def test_coleccion_vacia_invita_a_whatsapp(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["ropa"]))
        self.assertContains(respuesta, "Consultar por WhatsApp")

    def test_producto_oculto_no_se_ve(self):
        Producto.objects.filter(slug="tenis-con-mariposas").update(activo=False)
        respuesta = self.client.get(reverse("catalogo:producto", args=["tenis-con-mariposas"]))
        self.assertEqual(respuesta.status_code, 404)

    def test_detalle_producto_y_mensaje_whatsapp(self):
        respuesta = self.client.get(reverse("catalogo:producto", args=["baletas-rojas-con-colibries"]))
        self.assertContains(respuesta, "VIL-CAL-002")
        self.assertContains(respuesta, "wa.me/573175755506?text=Hola%2C%20Villart.%20Me%20interesa")

    def test_bolsos_tiene_subcategorias_y_piezas(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["bolsos"]))
        self.assertContains(respuesta, "Morrales")
        self.assertContains(respuesta, "Morral Delfín")

    def test_morrales_filtra_solo_morrales(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["morrales"]))
        self.assertContains(respuesta, "Morral Delfín")
        self.assertNotContains(respuesta, "Bandolera Clifford</h3>")

    def test_portapasaportes_y_galeria(self):
        respuesta = self.client.get(reverse("catalogo:coleccion", args=["accesorios"]))
        self.assertContains(respuesta, "Portapasaportes")
        conjunto = Producto.objects.get(slug="conjunto-lucas-y-morita")
        self.assertEqual(conjunto.imagenes.count(), 3)

    def test_ajustes_de_aretes_y_precios(self):
        self.assertFalse(Producto.objects.filter(slug="bandolera-clifford").exists())
        self.assertFalse(Producto.objects.filter(slug="aretes-colibries-gemelos").exists())
        self.assertTrue(Producto.objects.filter(slug="aretes-flor-roja", precio=35000).exists())
        self.assertFalse(Producto.objects.filter(categoria__slug="aretes").exclude(precio=35000).exists())
        self.assertFalse(Producto.objects.filter(categoria__slug="tenis").exclude(precio=220000).exists())
        self.assertFalse(Producto.objects.filter(categoria__slug="portapasaportes").exclude(precio=120000).exists())
        respuesta = self.client.get(reverse("catalogo:producto", args=["aretes-flor-roja"]))
        self.assertContains(respuesta, "$ 35.000")

    def test_direcciones_antiguas_redirigen(self):
        respuesta = self.client.get("/calzado/baletas/")
        self.assertRedirects(respuesta, "/colecciones/baletas/", status_code=301)

    def test_formato_pesos(self):
        self.assertEqual(pesos(180000), "$ 180.000")


class CompartirYBuscadoresTests(TestCase):
    def test_producto_tiene_vista_previa_para_compartir(self):
        producto = Producto.objects.get(slug="aretes-flor-roja")
        respuesta = self.client.get(producto.get_absolute_url())
        self.assertContains(respuesta, '<meta property="og:type" content="product">')
        self.assertContains(respuesta, f'<meta property="og:title" content="{producto.nombre} · $ 35.000 — Villart">')
        foto = producto.imagen_principal.imagen.url
        self.assertContains(respuesta, f'<meta property="og:image" content="http://testserver{foto}">')
        self.assertContains(respuesta, f'<link rel="canonical" href="http://testserver{producto.get_absolute_url()}">')

    def test_inicio_usa_la_portada_al_compartir(self):
        respuesta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(respuesta, 'content="http://testserver/static/img/portada-villart.webp"')

    def test_sitemap_lista_productos_y_colecciones(self):
        respuesta = self.client.get("/sitemap.xml")
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "http://testserver/producto/aretes-flor-roja/")
        self.assertContains(respuesta, "http://testserver/colecciones/tenis/")
        Producto.objects.filter(slug="aretes-flor-roja").update(activo=False)
        self.assertNotContains(self.client.get("/sitemap.xml"), "/producto/aretes-flor-roja/")

    def test_robots_apunta_al_sitemap(self):
        respuesta = self.client.get("/robots.txt")
        self.assertEqual(respuesta["Content-Type"], "text/plain")
        self.assertContains(respuesta, "Disallow: /admin/")
        self.assertContains(respuesta, "Sitemap: http://testserver/sitemap.xml")


@override_settings(MEDIA_ROOT="/tmp/villart-test-media")
class OptimizarImagenTests(TestCase):
    def test_foto_grande_se_reduce_y_pasa_a_webp(self):
        buffer = BytesIO()
        Image.new("RGB", (4000, 3000), "red").save(buffer, "JPEG")
        archivo = SimpleUploadedFile("foto.jpg", buffer.getvalue(), content_type="image/jpeg")
        producto = Producto.objects.first()
        foto = ImagenProducto.objects.create(producto=producto, imagen=archivo)
        self.assertTrue(foto.imagen.name.endswith(".webp"))
        with Image.open(foto.imagen.path) as resultado:
            self.assertEqual(resultado.width, 1600)
