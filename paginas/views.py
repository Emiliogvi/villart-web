from django.shortcuts import render

from catalogo.models import Categoria, Producto
from catalogo.tallas import TALLAS_DAMA

from .models import Testimonio


def inicio(request):
    return render(request, "paginas/inicio.html", {
        "colecciones": Categoria.objects.filter(padre__isnull=True),
        "destacados": (
            Producto.objects.publicados()
            .filter(destacado=True)
            .prefetch_related("imagenes")[:4]
        ),
        "testimonios": Testimonio.objects.publicados().select_related("producto")[:6],
    })


def guia_tallas(request):
    return render(request, "paginas/guia_tallas.html", {"tallas": TALLAS_DAMA})
