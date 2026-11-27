"""Productos nuevos del catálogo (27 nov 2026).

Agrega 12 piezas: 4 bolsos, 2 mocasines, 2 sandalias, 2 tenis y 1 par de aretes,
incluidas las piezas personalizadas de Orión y Lola.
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
    ("bolsos-de-mano", "Bolso Colibrí Turquesa Champán", "bolso-colibri-turquesa-champan", "VIL-BOL-018", True,
     "Bolso champán con asa redonda trenzada en negro y colibrí turquesa y violeta posado sobre una rama, "
     "entre hojas verdes. Incluye correa larga y herrajes dorados.", False),
    ("bolsos-de-mano", "Bolso Mariposa Pastel", "bolso-mariposa-pastel", "VIL-BOL-019", False,
     "Bolso blanco con asa redonda trenzada en rosa metalizado. Mariposa en rosa, lila y turquesa "
     "rodeada de ramas y flores amarillas. Incluye correa larga y herrajes dorados.", False),
    ("bandoleras", "Bandolera Colibrí Turquesa", "bandolera-colibri-turquesa", "VIL-BOL-020", False,
     "Bandolera champán con tapa, cierre giratorio dorado y asa negra. Colibrí turquesa de pico rojo "
     "entre hojas verdes. Incluye correa negra.", False),
    ("bolsos-de-mano", "Bolso Gato Orión", "bolso-gato-orion", "VIL-BOL-021", False,
     "Bolso plateado con asas trenzadas. Retrato del gato Orión, naranja y blanco, descansando entre la hierba.", True),
    ("bolsos-de-mano", "Bolso Lola", "bolso-lola", "VIL-BOL-022", True,
     "Bolso champán con asa trenzada y correa larga. Retrato de la gata Lola con su collar y flor rosada, "
     "entre ramas de flores.", True),
    ("mocasines", "Mocasines de Tacón Mariposa Coñac", "mocasines-tacon-mariposa-cognac", "VIL-CAL-009", True,
     "Mocasines de punta fina y tacón cuadrado en cuero coñac, con una mariposa en tonos café y marfil "
     "pintada en cada pie.", False),
    ("mocasines", "Mocasines Mariposa Pastel", "mocasines-mariposa-pastel", "VIL-CAL-010", False,
     "Mocasines blancos de tacón bajo rosado, con mariposa en rosa, lila y turquesa y ramas de flores "
     "en los costados. Combinan con el Bolso Mariposa Pastel.", False),
    ("sandalias", "Sandalias Orquídeas Moradas", "sandalias-orquideas-moradas", "VIL-CAL-011", True,
     "Sandalias blancas de tacón cuadrado con correa al tobillo y un ramillete de orquídeas moradas "
     "en cuero, pintadas a mano.", False),
    ("sandalias", "Sandalias Mariposa Fucsia", "sandalias-mariposa-fucsia", "VIL-CAL-013", False,
     "Sandalias de tacón bajo con banda turquesa y mariposa fucsia entre hojas. Plantilla y suela en naranja.", False),
    ("tenis", "Tenis Colibríes y Flores", "tenis-colibries-y-flores", "VIL-CAL-012", False,
     "Tenis blancos con detalles azul marino y dorado. Colibríes y flores fucsia pintados a ambos lados.", False),
    ("tenis", "Tenis Gato Orión", "tenis-gato-orion", "VIL-CAL-014", False,
     "Tenis blancos y plateados de suela alta con el retrato del gato Orión entre la hierba. "
     "Hacen juego con el Bolso Gato Orión.", True),
    ("aretes", "Aretes Orquídea Blanca", "aretes-orquidea-blanca", "VIL-ACC-022", False,
     "Orquídea de cuero blanco con bordes morados y centro amarillo, con barra dorada.", False),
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
        ("catalogo", "0005_aretes_y_precios"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
