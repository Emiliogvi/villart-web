from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Categoria, Producto


class PaginasSitemap(Sitemap):
    priority = 0.8

    def items(self):
        return ["paginas:inicio", "catalogo:todos", "paginas:por_mayor", "paginas:trabaja"]

    def location(self, item):
        return reverse(item)


class CategoriasSitemap(Sitemap):
    priority = 0.7

    def items(self):
        return Categoria.objects.all()


class ProductosSitemap(Sitemap):
    priority = 0.6

    def items(self):
        return Producto.objects.publicados().order_by("pk")

    def lastmod(self, producto):
        return producto.creado


SITEMAPS = {
    "paginas": PaginasSitemap,
    "colecciones": CategoriasSitemap,
    "productos": ProductosSitemap,
}
