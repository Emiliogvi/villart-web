"""Crea las colecciones de Villart y los primeros productos de ejemplo.

Las fotos se copian desde static/img a media/ para que luego se puedan
cambiar desde el panel de administración.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img"

COLECCIONES = [
    ("Calzado", "calzado", "calzado2.webp", "Mocasines, tenis, suecos, sandalias y baletas pintados a mano."),
    ("Bolsos", "bolsos", "coleccion-bolsos.webp", "Bolsos de cuero intervenidos a mano, piezas únicas."),
    ("Ropa", "ropa", "coleccion-ropas.webp", "Prendas pintadas a mano con flores, aves y mariposas."),
    ("Accesorios", "accesorios", "accesorios.webp", "Detalles pintados a mano para complementar tu estilo."),
    ("Combos", "combos", "combos.webp", "Conjuntos que combinan: calzado, bolso y más."),
]

TIPOS_CALZADO = [
    ("Mocasines", "mocasines", "calzado/mocasines.webp"),
    ("Tenis", "tenis", "calzado/tenis.webp"),
    ("Suecos", "suecos", "calzado/suecos.webp"),
    ("Sandalias", "sandalias", "calzado/sandalias.webp"),
    ("Baletas", "baletas", "calzado/baletas.webp"),
]

PRODUCTOS = [
    ("Tenis con mariposas", "tenis-con-mariposas", "VIL-CAL-001", "tenis", "calzado/tenis.webp"),
    ("Baletas rojas con colibríes", "baletas-rojas-con-colibries", "VIL-CAL-002", "baletas", "calzado/baletas.webp"),
]


def _copiar_imagen(campo, ruta_relativa):
    ruta = CARPETA_IMG / ruta_relativa
    destino = f"{campo.field.upload_to}{ruta.name}"
    if campo.storage.exists(destino):
        # La foto ya se copió antes (por ejemplo, al correr las pruebas).
        campo.name = destino
    elif ruta.exists():
        with ruta.open("rb") as archivo:
            campo.save(ruta.name, File(archivo), save=False)


def crear_datos(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for orden, (nombre, slug, imagen, descripcion) in enumerate(COLECCIONES, start=1):
        if Categoria.objects.filter(slug=slug).exists():
            continue
        categoria = Categoria(nombre=nombre, slug=slug, orden=orden, descripcion=descripcion)
        _copiar_imagen(categoria.imagen, imagen)
        categoria.save()

    calzado = Categoria.objects.get(slug="calzado")
    for orden, (nombre, slug, imagen) in enumerate(TIPOS_CALZADO, start=1):
        if Categoria.objects.filter(slug=slug).exists():
            continue
        tipo = Categoria(nombre=nombre, slug=slug, orden=orden, padre=calzado)
        _copiar_imagen(tipo.imagen, imagen)
        tipo.save()

    for nombre, slug, referencia, categoria_slug, imagen in PRODUCTOS:
        if Producto.objects.filter(slug=slug).exists():
            continue
        producto = Producto.objects.create(
            nombre=nombre,
            slug=slug,
            referencia=referencia,
            categoria=Categoria.objects.get(slug=categoria_slug),
            descripcion="Pintado a mano en nuestro taller de Bucaramanga.",
            estado="por_encargo",
            activo=True,
        )
        foto = ImagenProducto(producto=producto, texto_alternativo=nombre)
        _copiar_imagen(foto.imagen, imagen)
        foto.save()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(crear_datos, migrations.RunPython.noop),
    ]
