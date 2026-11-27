from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, render

from .models import Categoria, ImagenProducto, Producto


def _productos_publicados():
    return (
        Producto.objects.publicados()
        .select_related("categoria")
        .prefetch_related(Prefetch("imagenes", queryset=ImagenProducto.objects.all()))
    )


def todos(request):
    return render(request, "catalogo/coleccion.html", {
        "titulo": "Todos los productos",
        "productos": _productos_publicados(),
        "subcategorias": Categoria.objects.filter(padre__isnull=True),
        "mensaje_whatsapp": "Hola, Villart. Quisiera ver sus creaciones disponibles.",
    })


def coleccion(request, slug):
    categoria = get_object_or_404(Categoria.objects.select_related("padre"), slug=slug)
    subcategorias = categoria.subcategorias.all()
    productos = _productos_publicados().filter(
        Q(categoria=categoria) | Q(categoria__padre=categoria)
    )
    return render(request, "catalogo/coleccion.html", {
        "categoria": categoria,
        "titulo": categoria.nombre,
        "subcategorias": subcategorias,
        "hermanas": (
            categoria.padre.subcategorias.all() if categoria.padre_id else None
        ),
        "productos": productos,
        "mensaje_whatsapp": (
            f"Hola, Villart. Quisiera ver sus opciones de {categoria.nombre.lower()}."
        ),
    })


def producto(request, slug):
    item = get_object_or_404(_productos_publicados(), slug=slug)
    relacionados = (
        _productos_publicados()
        .filter(categoria=item.categoria)
        .exclude(pk=item.pk)[:4]
    )
    return render(request, "catalogo/producto.html", {
        "producto": item,
        "relacionados": relacionados,
        "mensaje_whatsapp": (
            f"Hola, Villart. Me interesa {item.nombre} (ref. {item.referencia})."
        ),
    })
