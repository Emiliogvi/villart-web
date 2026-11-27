"""Tercera tanda de productos (27 nov 2026).

- Crea la subcategoría Accesorios › Cinturones.
- Agrega 18 piezas sueltas y 1 conjunto.
Las fotos se toman de static/img/productos/<slug>.webp.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img" / "productos"
TALLER = "Pintado a mano en nuestro taller de Bucaramanga."
PRECIOS = {"aretes": 35000, "tenis": 220000}

# (categoría, nombre, slug, referencia, destacado, descripción)
PRODUCTOS = [
    # Bolsos
    ("bolsos-de-mano", "Bolso Tote Follaje Plateado", "bolso-tote-follaje-plateado", "VIL-BOL-026", False,
     "Bolso tote plateado con cremallera y asas al hombro. Hojas en lila, turquesa y dorado con pequeñas "
     "libélulas doradas."),
    ("bolsos-de-mano", "Bolso Hada Follow Your Dreams", "bolso-hada-follow-your-dreams", "VIL-BOL-029", True,
     "Bolso blanco con asa trenzada y correa tejida en lila y beige. Un hada sentada en la luna entre "
     "mariposas, con la frase «Follow your dreams»."),
    ("bandoleras", "Bandolera Colibrí Colorido", "bandolera-colibri-colorido", "VIL-BOL-027", True,
     "Bandolera blanca con tapa, cierre giratorio y asa dorada. Colibrí multicolor junto a una flor rosada "
     "sobre una rama con hojas."),
    ("bandoleras", "Bandolera Mariposa Rosa", "bandolera-mariposa-rosa", "VIL-BOL-028", False,
     "Bolso blanco de hombro con ribete y correa dorados y bolsillo frontal. Mariposa en rosa, lila y "
     "turquesa entre ramas y flores amarillas."),
    ("bandoleras", "Bandolera Mariposas Azules", "bandolera-mariposas-azules", "VIL-BOL-030", False,
     "Bandolera blanca con tapa y cierre giratorio dorado. Mariposas en azul y violeta sobre trazos de acuarela."),
    ("bandoleras", "Bandolera Mariposa Pastel", "bandolera-mariposa-pastel", "VIL-BOL-031", False,
     "Bandolera blanca con tapa, asa y correa doradas. Mariposa en rosa, lila y amarillo con hojas turquesa "
     "y una rama florecida."),
    ("bandoleras", "Bandolera Orquídea Rosa", "bandolera-orquidea-rosa", "VIL-BOL-032", False,
     "Bandolera blanca con cremallera y herrajes dorados. Una orquídea grande en rosa y amarillo pintada en "
     "el frente. Combina con los Mocasines Orquídea Rosa."),
    # Calzado
    ("sandalias", "Sandalias Libélulas Doradas", "sandalias-libelulas-doradas", "VIL-CAL-021", False,
     "Sandalias blancas planas de tiras cruzadas con hebilla dorada al tobillo. Libélulas y hojas doradas "
     "en las tiras."),
    ("sandalias", "Sandalias Mariposas y Hojas", "sandalias-mariposas-y-hojas", "VIL-CAL-027", False,
     "Sandalias blancas de banda ancha y tacón bajo, con mariposas amarillas y azules entre hojas verdes."),
    ("mocasines", "Mocasines Orquídea Rosa", "mocasines-orquidea-rosa", "VIL-CAL-026", False,
     "Mocasines rosa champán con una orquídea en rosa y amarillo pintada en el empeine. Plantilla acolchada."),
    ("tenis", "Tenis Noche Estrellada", "tenis-noche-estrellada", "VIL-CAL-028", True,
     "Tenis de plataforma con detalles aguamarina y dorados, con un cielo estrellado de remolinos azules y "
     "amarillos inspirado en Van Gogh."),
    ("tenis", "Tenis Margaritas", "tenis-margaritas", "VIL-CAL-022", False,
     "Tenis blancos con margaritas sobre un fondo azul cielo y talonera dorada."),
    ("tenis", "Tenis Colibrí y Mariposas", "tenis-colibri-y-mariposas", "VIL-CAL-024", False,
     "Tenis blancos con verde salvia y detalles dorados. Colibrí y mariposas naranjas entre hojas."),
    ("tenis", "Tenis Hada y Mariposas Azules", "tenis-hada-mariposas-azules", "VIL-CAL-023", False,
     "Tenis de plataforma blancos con azul. Un hada sentada en la luna rodeada de mariposas azules."),
    ("tenis", "Tenis Hada Follow Your Dreams", "tenis-hada-follow-your-dreams", "VIL-CAL-025", False,
     "Tenis blancos de plataforma con un hada, mariposas rosadas y la frase «Follow your dreams». "
     "Hacen juego con el Bolso Hada Follow Your Dreams."),
    # Accesorios
    ("aretes", "Aretes Flor Amarilla", "aretes-flor-amarilla", "VIL-ACC-023", False,
     "Dos flores de cuero en amarillo y nácar, una sobre otra, con gancho dorado labrado."),
    ("aretes", "Aretes Flor Azul Cielo", "aretes-flor-azul-cielo", "VIL-ACC-024", False,
     "Dos flores de cuero en azul cielo y turquesa con nervios morados, con gancho dorado labrado."),
    ("cinturones", "Cinturón Mariposas Rosa", "cinturon-mariposas-rosa", "VIL-ACC-025", False,
     "Cinturón en cuero rosa metalizado con hebilla dorada y mariposas fucsia con hojas turquesa."),
    # Conjuntos
    ("combos", "Conjunto Colibrí y Mariposas", "conjunto-colibri-y-mariposas", "VIL-COM-017", True,
     "Bandolera blanca con tapa y Tenis Colibrí y Mariposas, con el mismo colibrí y mariposas naranjas."),
]


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    accesorios = Categoria.objects.filter(slug="accesorios").first()
    if accesorios and not Categoria.objects.filter(slug="cinturones").exists():
        Categoria.objects.create(
            nombre="Cinturones", slug="cinturones", padre=accesorios, orden=5,
            descripcion="Cinturones de cuero pintados a mano.",
        )

    for cat_slug, nombre, slug, referencia, destacado, descripcion in PRODUCTOS:
        categoria = Categoria.objects.filter(slug=cat_slug).first()
        if not categoria or Producto.objects.filter(slug=slug).exists():
            continue
        producto = Producto.objects.create(
            nombre=nombre, slug=slug, referencia=referencia, categoria=categoria,
            descripcion=f"{descripcion}\n\n{TALLER}", precio=PRECIOS.get(cat_slug),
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
    Categoria.objects.filter(slug="cinturones", productos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0007_productos_y_conjuntos"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
