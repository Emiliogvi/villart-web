"""Quinta tanda de productos (27 nov 2026).

Agrega 16 piezas sueltas y 4 conjuntos.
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
PRECIOS = {"aretes": 35000, "tenis": 220000}

# (categoría, nombre, slug, referencia, destacado, descripción, personalizado)
PRODUCTOS = [
    # Bolsos
    ("bolsos-de-mano", "Bolso Tote Jaguar", "bolso-tote-jaguar", "VIL-BOL-038", True,
     "Bolso tote blanco con asas al hombro. Un jaguar entre follaje de selva con una mariposa naranja.", False),
    ("bolsos-de-mano", "Bolso Caballos", "bolso-caballos", "VIL-BOL-039", True,
     "Bolso semicircular blanco con asas doradas. Retratos de un caballo blanco y uno negro entre espigas doradas.", False),
    ("bandoleras", "Bandolera Colibrí y Rosas", "bandolera-colibri-y-rosas", "VIL-BOL-036", False,
     "Bandolera blanca con tapa, asa rosada y cierre giratorio dorado. Colibrí en vuelo junto a un ramo de "
     "rosas. Combina con los Tenis Colibrí y Rosas.", False),
    ("bandoleras", "Bandolera Negra Colibrí y Libélulas", "bandolera-colibri-libelulas-negra", "VIL-BOL-040", False,
     "Bandolera negra con ribete blanco y correa tejida en naranja, azul y verde. Colibrí multicolor y "
     "libélulas entre flores y hojas.", False),
    ("bandoleras", "Bandolera Negra Mariposas Multicolor", "bandolera-mariposas-multicolor-negra", "VIL-BOL-041", False,
     "Bandolera negra con ribete dorado y correa tejida multicolor. Un vuelo de mariposas en rosa, azul, "
     "dorado y naranja.", False),
    ("morrales", "Morral Dos Gatos", "morral-dos-gatos", "VIL-BOL-037", False,
     "Morral blanco con negro, borla y herrajes dorados. Retrato de dos gatos, uno atigrado y uno negro "
     "con collar rosado.", True),
    # Calzado
    ("mocasines", "Mocasines Rojos Colibrí", "mocasines-rojos-colibri", "VIL-CAL-040", True,
     "Mocasines rojos con colibríes de alas doradas y flores naranjas. Tacón bajo de madera.", False),
    ("mocasines", "Mocasines Negros Orquídea y Colibrí", "mocasines-orquidea-colibri-negros", "VIL-CAL-038", False,
     "Mocasines negros de punta fina con una orquídea morada y un colibrí. Plantilla morada y tacón de madera.", False),
    ("mocasines", "Mocasines Dorados Colibrí Turquesa", "mocasines-colibri-turquesa-dorados", "VIL-CAL-042", False,
     "Mocasines dorados con colibrí turquesa entre hojas verdes, plantilla fucsia y tacón morado.", False),
    ("mocasines", "Mocasines Hada", "mocasines-hada", "VIL-CAL-044", False,
     "Mocasines rosa nacarado de suela blanca con un hada de alas en tonos pastel.", False),
    ("sandalias", "Sandalias Periquitos", "sandalias-periquitos", "VIL-CAL-043", False,
     "Sandalias blancas de tacón cuadrado con plantilla verde limón. Un periquito verde y uno azul sobre ramas.", False),
    ("tenis", "Tenis Colibrí Champán", "tenis-colibri-champan", "VIL-CAL-045", False,
     "Tenis champán con detalles dorados y suela caramelo. Colibrí, flores y mariposa a los lados.", False),
    ("tenis", "Tenis Colibrí y Orquídeas Amarillas", "tenis-colibri-orquideas-amarillas", "VIL-CAL-039", False,
     "Tenis blancos con detalle dorado, colibrí y orquídeas amarillas y rosadas.", False),
    ("tenis", "Tenis Colibrí y Flores Naranjas", "tenis-colibri-flores-naranja", "VIL-CAL-041", False,
     "Tenis blancos con negro y dorado. Colibrí, mariposa amarilla y flores naranjas.", False),
    ("tenis", "Tenis Negros Mariposas", "tenis-negros-mariposas", "VIL-CAL-046", False,
     "Tenis negros con talonera dorada y un vuelo de mariposas en dorado, rosa y azul.", False),
    # Accesorios
    ("aretes", "Aretes Flor Azul Cobalto", "aretes-flor-azul-cobalto", "VIL-ACC-027", False,
     "Dos flores de cuero en azul cobalto y blanco nacarado con centro negro. Gancho dorado labrado.", False),
    # Conjuntos
    ("combos", "Conjunto Hada Follow Your Dreams", "conjunto-hada-follow-your-dreams", "VIL-COM-024", True,
     "Bolso y Tenis Hada Follow Your Dreams.", False),
    ("combos", "Conjunto Colibrí y Rosas", "conjunto-colibri-y-rosas", "VIL-COM-026", False,
     "Bandolera Colibrí y Rosas y Tenis Colibrí y Rosas.", False),
    ("combos", "Conjunto Follaje y Libélulas", "conjunto-follaje-y-libelulas", "VIL-COM-025", False,
     "Bolso Tote Follaje Plateado y Sandalias Libélulas Doradas.", False),
    ("combos", "Conjunto Mariposas Fucsia Champán", "conjunto-mariposas-fucsia-champan", "VIL-COM-027", False,
     "Bolso Mariposas Fucsia Champán, Mocasines Mariposas Fucsia y cinturón a juego.", False),
]


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for cat_slug, nombre, slug, referencia, destacado, descripcion, personalizado in PRODUCTOS:
        categoria = Categoria.objects.filter(slug=cat_slug).first()
        if not categoria or Producto.objects.filter(slug=slug).exists():
            continue
        texto = descripcion
        if personalizado:
            texto += f"\n\n{PERSONALIZADO}"
        producto = Producto.objects.create(
            nombre=nombre, slug=slug, referencia=referencia, categoria=categoria,
            descripcion=f"{texto}\n\n{TALLER}", precio=PRECIOS.get(cat_slug),
            estado="por_encargo", activo=True, destacado=destacado,
        )
        ruta = CARPETA_IMG / f"{slug}.webp"
        if ruta.exists():
            foto = ImagenProducto(producto=producto, texto_alternativo=nombre)
            destino = f"productos/{slug}.webp"
            if default_storage.exists(destino):
                foto.imagen.name = destino
            else:
                with ruta.open("rb") as archivo:
                    foto.imagen.save(ruta.name, File(archivo), save=False)
            foto.save()


def revertir(apps, schema_editor):
    Producto = apps.get_model("catalogo", "Producto")
    Producto.objects.filter(slug__in=[p[2] for p in PRODUCTOS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0009_cuarta_tanda"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
