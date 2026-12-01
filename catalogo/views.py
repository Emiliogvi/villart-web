from django.db.models import Prefetch, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET

from .busqueda import buscar as buscar_productos
from .busqueda import referencia_exacta
from .models import Categoria, ImagenProducto, Producto
from .tallas import TALLAS_DAMA
from .templatetags.villart import pesos


def _productos_publicados():
    return (
        Producto.objects.publicados()
        .select_related("categoria", "categoria__padre")
        .prefetch_related(Prefetch("imagenes", queryset=ImagenProducto.objects.all()))
    )


def _pide_talla(producto):
    """Calzado y conjuntos (que suelen incluir zapatos) necesitan talla."""
    categorias = {producto.categoria.slug}
    if producto.categoria.padre_id:
        categorias.add(producto.categoria.padre.slug)
    return bool(categorias & {"calzado", "combos"})


def buscar(request):
    consulta = request.GET.get("q", "").strip()[:80]
    productos = list(_productos_publicados()) if consulta else []

    exacto = referencia_exacta(productos, consulta) if consulta else None
    if exacto:
        return redirect(exacto)

    return render(request, "catalogo/buscar.html", {
        "consulta": consulta,
        "productos": buscar_productos(productos, consulta),
        "mensaje_whatsapp": (
            f"Hola, Villart. Busqué «{consulta}» en la página y quisiera más información."
            if consulta else "Hola, Villart. Quisiera ver sus creaciones disponibles."
        ),
    })


def mi_lista(request):
    return render(request, "catalogo/mi_lista.html", {"tallas": TALLAS_DAMA})


@require_GET
def mi_lista_datos(request):
    """Datos actuales de los productos guardados en la lista del navegador."""
    slugs = [s for s in request.GET.get("slugs", "").split(",") if s][:50]
    productos = {p.slug: p for p in _productos_publicados().filter(slug__in=slugs)}
    datos = []
    for slug in slugs:
        producto = productos.get(slug)
        if not producto:
            continue
        foto = producto.imagen_principal
        datos.append({
            "slug": producto.slug,
            "nombre": producto.nombre,
            "referencia": producto.referencia,
            "precio": producto.precio,
            "precio_texto": pesos(producto.precio) or "Precio a consultar",
            "url": producto.get_absolute_url(),
            "imagen": foto.imagen.url if foto else "",
            "pide_talla": _pide_talla(producto),
        })
    return JsonResponse({"productos": datos})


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
        "pide_talla": _pide_talla(item),
        "mensaje_whatsapp": (
            f"Hola, Villart. Me interesa {item.nombre} (ref. {item.referencia})."
        ),
    })
