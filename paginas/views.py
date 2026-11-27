from django.shortcuts import render

from catalogo.models import Categoria, Producto


def inicio(request):
    return render(request, "paginas/inicio.html", {
        "colecciones": Categoria.objects.filter(padre__isnull=True),
        "destacados": (
            Producto.objects.publicados()
            .filter(destacado=True)
            .prefetch_related("imagenes")[:4]
        ),
    })
