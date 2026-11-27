"""Séptima tanda de productos (27 nov 2026).

- Agrega 11 piezas sueltas y 6 conjuntos.
- Agrega una segunda foto a los Tenis Colibrí Champán.
Las fotos se toman de static/img/productos/<slug>.webp.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img" / "productos"
TALLER = "Pintado a mano en nuestro taller de Bucaramanga."
PERSONALIZADO = "Pieza personalizada: pintamos el retrato de tu mascota a partir de una foto."
CON_NOMBRE = "Pieza personalizada: pintamos el nombre que quieras."
PRECIOS = {"aretes": 35000, "tenis": 220000}

# (categoría, nombre, slug, referencia, destacado, descripción, nota extra)
PRODUCTOS = [
    # Bolsos
    ("bandoleras", "Bandolera Colibrí Ocre", "bandolera-colibri-ocre", "VIL-BOL-047", False,
     "Bandolera blanca con ribete dorado, bolsillo frontal y correa tejida. Colibrí ocre entre hojas rosadas. "
     "Combina con los Tenis Colibrí Ocre.", None),
    ("bolsos-de-mano", "Bolso Beige Colibríes y Flores", "bolso-colibries-flores-beige", "VIL-BOL-048", True,
     "Bolso beige con asas trenzadas y correa tejida en negro y beige. Dos colibríes azules y flores naranjas.", None),
    ("morrales", "Morral Colibrí Beige", "morral-colibri-beige", "VIL-BOL-049", False,
     "Morral beige con detalles caramelo y bolsillo frontal blanco. Colibrí, mariposas y flor blanca.", None),
    # Calzado
    ("mocasines", "Mocasines Pavo Real", "mocasines-pavo-real", "VIL-CAL-055", True,
     "Mocasines azul cielo de plataforma con un pavo real de plumas doradas y azules en el empeine.", None),
    ("baletas", "Baletas Colibrí Violeta", "baletas-colibri-violeta", "VIL-CAL-056", False,
     "Baletas blancas destalonadas con hebilla dorada y plantilla fucsia. Colibrí en violeta y amarillo "
     "con ramas de colores.", None),
    ("tenis", "Tenis Abejas", "tenis-abejas", "VIL-CAL-057", False,
     "Tenis blancos con dorado y cordones dorados. Abejas y flores blancas pintadas a los lados.", None),
    ("tenis", "Tenis Caballo y Flores", "tenis-caballo-flores", "VIL-CAL-058", False,
     "Tenis blancos con un caballo negro coronado de flores rosadas y amarillas.", None),
    # Accesorios
    ("cinturones", "Cinturón Colibrí y Margaritas", "cinturon-colibri-margaritas", "VIL-ACC-030", False,
     "Cinturón marfil con hebilla dorada, colibrí y margaritas rosadas.", None),
    ("cinturones", "Cinturón Libélulas Celeste", "cinturon-libelulas-celeste", "VIL-ACC-033", False,
     "Cinturón reversible: un lado azul cielo liso y el otro marfil con libélulas pintadas. Hebilla dorada.", None),
    ("billeteras", "Billetera Katherine", "billetera-katherine", "VIL-ACC-031", False,
     "Billetera plateada con mariposas en rosa, azul y amarillo y el nombre Katherine.", CON_NOMBRE),
    ("billeteras", "Billetera Roja Mariposas", "billetera-roja-mariposas", "VIL-ACC-032", True,
     "Billetera roja con cremallera dorada y mariposas en azul, rosa y amarillo con ramas doradas.", None),
    # Conjuntos
    ("combos", "Conjunto Colibrí y Libélulas Negro", "conjunto-colibri-libelulas-negro", "VIL-COM-033", False,
     "Bandolera Negra Colibrí y Libélulas y Tenis Negros Colibrí y Libélulas.", None),
    ("combos", "Conjunto Colibrí y Margaritas", "conjunto-colibri-margaritas", "VIL-COM-034", True,
     "Bolso Tote Colibrí y Margaritas, Tenis Colibrí y Margaritas y Billetera Colibrí y Margaritas.", None),
    ("combos", "Conjunto Colibrí y Margaritas con Mocasines", "conjunto-colibri-margaritas-mocasines", "VIL-COM-035", False,
     "Bolso Tote Colibrí y Margaritas, Mocasines Colibrí y Margaritas y Cinturón Colibrí y Margaritas.", None),
    ("combos", "Conjunto Colibrí Beige", "conjunto-colibri-beige", "VIL-COM-036", False,
     "Bolso Colibrí Beige y Tenis Colibrí Champán.", None),
    ("combos", "Conjunto Jaguar", "conjunto-jaguar", "VIL-COM-037", True,
     "Bolso Tote Jaguar y Tenis Jaguar Blancos.", None),
    ("combos", "Conjunto Mariposas Doradas", "conjunto-mariposas-doradas", "VIL-COM-038", False,
     "Bolso Tote Mariposas Doradas y Tenis Mariposas Doradas.", None),
]

# (slug del producto, archivo de la foto adicional)
FOTOS_EXTRA = [("tenis-colibri-champan", "tenis-colibri-champan-2")]


def _guardar_foto(ImagenProducto, producto, archivo, orden=0):
    ruta = CARPETA_IMG / f"{archivo}.webp"
    if not ruta.exists():
        return
    foto = ImagenProducto(producto=producto, texto_alternativo=producto.nombre, orden=orden)
    destino = f"productos/{archivo}.webp"
    if default_storage.exists(destino):
        foto.imagen.name = destino
    else:
        with ruta.open("rb") as f:
            foto.imagen.save(ruta.name, File(f), save=False)
    foto.save()


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for cat_slug, nombre, slug, referencia, destacado, descripcion, nota in PRODUCTOS:
        categoria = Categoria.objects.filter(slug=cat_slug).first()
        if not categoria or Producto.objects.filter(slug=slug).exists():
            continue
        texto = f"{descripcion}\n\n{nota}" if nota else descripcion
        producto = Producto.objects.create(
            nombre=nombre, slug=slug, referencia=referencia, categoria=categoria,
            descripcion=f"{texto}\n\n{TALLER}", precio=PRECIOS.get(cat_slug),
            estado="por_encargo", activo=True, destacado=destacado,
        )
        _guardar_foto(ImagenProducto, producto, slug)

    for slug, archivo in FOTOS_EXTRA:
        producto = Producto.objects.filter(slug=slug).first()
        if producto and not producto.imagenes.filter(imagen=f"productos/{archivo}.webp").exists():
            _guardar_foto(ImagenProducto, producto, archivo, orden=1)


def revertir(apps, schema_editor):
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")
    Producto.objects.filter(slug__in=[p[2] for p in PRODUCTOS]).delete()
    for slug, archivo in FOTOS_EXTRA:
        ImagenProducto.objects.filter(producto__slug=slug, imagen=f"productos/{archivo}.webp").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0011_sexta_tanda"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
