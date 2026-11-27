"""Sexta tanda de productos (27 nov 2026).

- Crea la subcategoría Accesorios › Billeteras.
- Marca el Bolso Caballos como personalizado (retratos de Platino y Terremoto).
- Agrega 15 piezas sueltas y 5 conjuntos.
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
    ("bolsos-de-mano", "Bolso Colibríes y Orquídeas", "bolso-colibries-orquideas", "VIL-BOL-045", True,
     "Bolso semicircular blanco con asas doradas. Dos colibríes entre orquídeas amarillas y hojas verdes. "
     "Combina con los Tenis Colibrí y Orquídeas Amarillas.", False),
    ("bolsos-de-mano", "Bolso Colibrí Beige", "bolso-colibri-beige", "VIL-BOL-044", False,
     "Bolso beige con asa trenzada y correa larga. Colibrí, mariposa y una flor grande en tonos crema y lila.", False),
    ("bolsos-de-mano", "Bolso Tote Colibrí y Margaritas", "bolso-tote-colibri", "VIL-BOL-042", False,
     "Bolso tote marfil con asas al hombro. Colibrí verde con alas doradas entre margaritas rosadas.", False),
    ("bolsos-de-mano", "Bolso Tote Mariposas Doradas", "bolso-tote-mariposas-doradas", "VIL-BOL-043", False,
     "Bolso tote dorado con asas tejidas en beige. Tres mariposas en amarillo y marfil.", False),
    ("bandoleras", "Bandolera Negra Colibríes y Flores", "bandolera-colibries-flores-negra", "VIL-BOL-046", True,
     "Bandolera negra con ribete dorado y correa tejida multicolor. Dos colibríes y una mariposa entre "
     "flores naranjas.", False),
    # Calzado
    ("mocasines", "Mocasines Colibrí y Margaritas", "mocasines-colibri-margaritas", "VIL-CAL-048", False,
     "Mocasines dorados de suela alta con empeine blanco. Colibrí y margaritas rosadas pintados a mano.", False),
    ("mocasines", "Mocasines Mariposa Dorada", "mocasines-mariposa-dorada", "VIL-CAL-052", False,
     "Mocasines dorados de suela alta con empeine blanco y una mariposa amarilla.", False),
    ("tenis", "Tenis Platino y Terremoto", "tenis-platino-y-terremoto", "VIL-CAL-050", True,
     "Tenis blancos y dorados con los retratos de los caballos Platino y Terremoto, uno en cada pie. "
     "Hacen juego con el Bolso Caballos.", True),
    ("tenis", "Tenis Jaguar Blancos", "tenis-jaguar-blancos", "VIL-CAL-051", False,
     "Tenis blancos de plataforma con un jaguar entre hojas y mariposas naranjas. Combinan con el Bolso Tote Jaguar.", False),
    ("tenis", "Tenis Negros Colibrí y Libélulas", "tenis-negros-colibri-libelulas", "VIL-CAL-054", False,
     "Tenis negros con detalles blancos, colibrí multicolor y libélulas. Combinan con la Bandolera Negra "
     "Colibrí y Libélulas.", False),
    ("tenis", "Tenis Colibrí y Margaritas", "tenis-colibri-margaritas", "VIL-CAL-049", False,
     "Tenis blancos con dorado, colibrí y margaritas rosadas.", False),
    ("tenis", "Tenis Colibrí Ocre", "tenis-colibri-ocre", "VIL-CAL-053", False,
     "Tenis blancos de plataforma con dorado. Colibrí ocre y hojas rosadas.", False),
    ("tenis", "Tenis Mariposas Doradas", "tenis-mariposas-doradas", "VIL-CAL-047", False,
     "Tenis blancos con dorado y mariposas en amarillo y plata.", False),
    # Accesorios
    ("aretes", "Aretes Flor Fucsia", "aretes-flor-fucsia", "VIL-ACC-029", False,
     "Dos flores de cuero en fucsia y nácar con nervios morados. Gancho dorado labrado.", False),
    ("billeteras", "Billetera Colibrí y Margaritas", "billetera-colibri-margaritas", "VIL-ACC-028", False,
     "Billetera marfil tipo sobre con colibrí, margaritas rosadas y hojas doradas.", False),
    # Conjuntos
    ("combos", "Conjunto Caballos", "conjunto-caballos", "VIL-COM-028", True,
     "Bolso Caballos y Tenis Platino y Terremoto.", True),
    ("combos", "Conjunto Colibríes y Orquídeas", "conjunto-colibries-y-orquideas", "VIL-COM-029", False,
     "Bolso Colibríes y Orquídeas y Tenis Colibrí y Orquídeas Amarillas.", False),
    ("combos", "Conjunto Colibríes y Flores Naranjas", "conjunto-colibries-flores-naranja", "VIL-COM-030", False,
     "Bandolera Negra Colibríes y Flores y Tenis Colibrí y Flores Naranjas.", False),
    ("combos", "Conjunto Colibrí Ocre", "conjunto-colibri-ocre", "VIL-COM-031", False,
     "Bandolera blanca con correa tejida y Tenis Colibrí Ocre, con el mismo colibrí y hojas rosadas.", False),
    ("combos", "Conjunto Mariposas Negro", "conjunto-mariposas-negro", "VIL-COM-032", False,
     "Bandolera Negra Mariposas Multicolor y Tenis Negros Mariposas.", False),
]


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    accesorios = Categoria.objects.filter(slug="accesorios").first()
    if accesorios and not Categoria.objects.filter(slug="billeteras").exists():
        Categoria.objects.create(
            nombre="Billeteras", slug="billeteras", padre=accesorios, orden=6,
            descripcion="Billeteras de cuero pintadas a mano.",
        )

    caballos = Producto.objects.filter(slug="bolso-caballos").first()
    if caballos and PERSONALIZADO not in caballos.descripcion:
        caballos.descripcion = caballos.descripcion.replace(
            f"\n\n{TALLER}", f"\n\n{PERSONALIZADO}\n\n{TALLER}"
        )
        caballos.save(update_fields=["descripcion"])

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
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    Producto.objects.filter(slug__in=[p[2] for p in PRODUCTOS]).delete()
    Categoria.objects.filter(slug="billeteras", productos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0010_quinta_tanda"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
