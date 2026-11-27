"""Segunda tanda de productos (27 nov 2026).

- Crea la subcategoría Calzado › Tacones.
- Agrega 9 piezas sueltas (3 bolsos, 1 tacón y 5 tenis) y 8 conjuntos.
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
PRECIOS = {"tenis": 220000}

# (categoría, nombre, slug, referencia, destacado, descripción, personalizado)
PRODUCTOS = [
    # Piezas sueltas
    ("bandoleras", "Bandolera Libélulas Blanco y Negro", "bandolera-libelulas-blanco-negro", "VIL-BOL-023", False,
     "Bandolera blanca con laterales y ribete negros, bolsillo frontal y cremalleras doradas. Libélulas en "
     "dorado y gris pintadas en el frente y a lo largo de la correa.", False),
    ("bolsos-de-mano", "Bolso Mariposas Ámbar", "bolso-mariposas-ambar", "VIL-BOL-024", True,
     "Bolso coñac con asa redonda trenzada en dorado y tres mariposas ámbar sobre un fondo en tonos café. "
     "Incluye correa larga y herrajes dorados.", False),
    ("bolsos-de-mano", "Sobre Libélula Multicolor", "sobre-libelula-multicolor", "VIL-BOL-025", False,
     "Sobre de mano champán con cremallera y manija de muñeca. Libélula en rosa, azul y verde con trazos de "
     "colores y puntos.", False),
    ("tacones", "Tacones Libélula Multicolor", "tacones-libelula-multicolor", "VIL-CAL-016", True,
     "Zapatos champán de tacón cuadrado con correa al tobillo. Libélula multicolor en la punta y trazos de "
     "colores en el talón.", False),
    ("tenis", "Tenis Libélulas Blanco y Negro", "tenis-libelulas-blanco-negro", "VIL-CAL-015", False,
     "Tenis blancos con negro y suela alta, con libélulas doradas pintadas a los lados.", False),
    ("tenis", "Tenis Jaguar", "tenis-jaguar", "VIL-CAL-017", True,
     "Tenis negros con detalles dorados y cordones trenzados. Un jaguar asoma entre hojas de selva pintadas "
     "a cada lado.", False),
    ("tenis", "Tenis Perrito y Lirios", "tenis-perrito-y-lirios", "VIL-CAL-018", False,
     "Tenis blancos y plateados con un cachorro rodeado de lirios rosados sobre fondo lila y turquesa.", True),
    ("tenis", "Tenis Kaiser", "tenis-kaiser", "VIL-CAL-019", False,
     "Tenis blancos de suela alta con el retrato de Kaiser, lirios naranjas y huellitas sobre fondo de colores.", True),
    ("tenis", "Tenis Good Vibes Mariposas Azules", "tenis-mariposas-azules", "VIL-CAL-020", False,
     "Tenis blancos con detalles azules, luna, estrellas y mariposas azules, con la frase «good vibes».", False),
    # Conjuntos
    ("combos", "Conjunto Mariposa Pastel", "conjunto-mariposa-pastel", "VIL-COM-009", False,
     "Bolso Mariposa Pastel y Mocasines Mariposa Pastel: blanco con rosa y mariposas en tonos pastel.", False),
    ("combos", "Conjunto Libélulas Blanco y Negro", "conjunto-libelulas-blanco-negro", "VIL-COM-010", False,
     "Bandolera y tenis en blanco y negro con libélulas doradas pintadas a mano.", False),
    ("combos", "Conjunto Libélula Multicolor", "conjunto-libelula-multicolor", "VIL-COM-011", False,
     "Sobre de mano y tacones champán con la misma libélula multicolor.", False),
    ("combos", "Conjunto Mariposas Ámbar", "conjunto-mariposas-ambar", "VIL-COM-012", True,
     "Bolso Mariposas Ámbar con zapatos coñac de tacón y mariposa a juego.", False),
    ("combos", "Conjunto Orión", "conjunto-orion", "VIL-COM-013", False,
     "Bolso Gato Orión y Tenis Gato Orión con el mismo retrato.", True),
    ("combos", "Conjunto Colibrí Turquesa Champán", "conjunto-colibri-turquesa-champan", "VIL-COM-014", False,
     "Bolso Colibrí Turquesa Champán con mocasines dorados y colibrí a juego.", False),
    ("combos", "Conjunto Bandolera Colibrí Turquesa", "conjunto-bandolera-colibri-turquesa", "VIL-COM-015", False,
     "Bandolera Colibrí Turquesa con mocasines dorados de tacón morado y colibrí a juego.", False),
    ("combos", "Conjunto Orquídeas Moradas", "conjunto-orquideas-moradas", "VIL-COM-016", True,
     "Sandalias Orquídeas Moradas y Aretes Orquídea Blanca: el mismo ramillete de orquídeas en cuero.", False),
]


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    calzado = Categoria.objects.filter(slug="calzado").first()
    if calzado and not Categoria.objects.filter(slug="tacones").exists():
        Categoria.objects.create(
            nombre="Tacones", slug="tacones", padre=calzado, orden=6,
            descripcion="Zapatos de tacón pintados a mano.",
        )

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
    Categoria.objects.filter(slug="tacones", productos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0006_productos_nuevos"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
