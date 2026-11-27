"""Octava tanda de productos (27 nov 2026).

Agrega 15 piezas sueltas y 5 conjuntos.
Las fotos se toman de static/img/productos/<slug>.webp.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img" / "productos"
TALLER = "Pintado a mano en nuestro taller de Bucaramanga."
CON_NOMBRE = "Pieza personalizada: pintamos el nombre que quieras."
PRECIOS = {"aretes": 35000, "tenis": 220000}

# (categoría, nombre, slug, referencia, destacado, descripción, nota extra)
PRODUCTOS = [
    # Bolsos
    ("morrales", "Morral Mariposas Doradas", "morral-mariposas-doradas", "VIL-BOL-050", False,
     "Morral blanco con mariposas y ramas en tonos dorados y ocre.", None),
    ("bandoleras", "Bandolera Negra Mariposas de Colores", "bandolera-mariposas-tapa-negra", "VIL-BOL-051", True,
     "Bandolera negra con tapa, cierre giratorio dorado y correa tejida en blanco y negro. Mariposas en "
     "amarillo, rosa y azul sobre trazos morados y verdes.", None),
    ("bolsos-de-mano", "Bolso Mariposas y Girasoles", "bolso-mariposas-girasoles", "VIL-BOL-052", True,
     "Bolso semicircular gris perla con asas coñac. Mariposas, girasoles y ramas doradas. Combina con los "
     "Tacones Mariposas y Girasoles.", None),
    ("bolsos-de-mano", "Bolso Colibrí Violeta", "bolso-colibri-violeta", "VIL-BOL-053", False,
     "Bolso blanco con asas doradas y correa larga. Colibrí en azul y violeta con ramas de colores.", None),
    # Calzado
    ("tacones", "Tacones Mariposa Negros", "tacones-mariposa-negros", "VIL-CAL-059", False,
     "Zapatos negros destalonados de punta fina y tacón bajo. Mariposa amarilla, azul y naranja sobre trazos "
     "naranjas.", None),
    ("tacones", "Tacones Colibrí Iridiscente", "tacones-colibri-blancos", "VIL-CAL-060", False,
     "Zapatos blancos destalonados con tacón de madera y correa caramelo. Colibrí iridiscente y flores rosadas.", None),
    ("tacones", "Tacones Pájaro Menta", "tacones-pajaro-menta", "VIL-CAL-061", False,
     "Zapatos verde menta destalonados de punta fina con un pájaro de colores sobre una rama.", None),
    ("tacones", "Tacones Zorros", "tacones-zorros", "VIL-CAL-062", True,
     "Zapatos naranja destalonados con un zorro entre hojas de otoño pintado en cada pie.", None),
    ("tacones", "Tacones Colibrí y Flores", "tacones-colibri-flores", "VIL-CAL-063", False,
     "Zapatos blancos destalonados con plantilla rosada. Colibrí verde entre flores naranjas y amarillas.", None),
    ("tacones", "Tacones Mariposas y Girasoles", "tacones-mariposas-girasoles", "VIL-CAL-064", False,
     "Zapatos blancos destalonados con tacón coñac. Mariposas, girasoles y ramas doradas. Combinan con el "
     "Bolso Mariposas y Girasoles.", None),
    ("mocasines", "Mocasines Hada Azul", "mocasines-hada-azul", "VIL-CAL-065", False,
     "Mocasines azul marino y blanco con un hada de alas lilas sobre fondo azul.", None),
    # Billeteras
    ("billeteras", "Billetera Roja Colibrí", "billetera-roja-colibri", "VIL-ACC-036", False,
     "Billetera roja con cremallera dorada, colibrí y flores naranjas.", None),
    ("billeteras", "Billetera Tatiana", "billetera-tatiana", "VIL-ACC-034", False,
     "Billetera negra con colibrí, flores moradas y el nombre Tatiana A. en dorado.", CON_NOMBRE),
    ("billeteras", "Billetera Alexa", "billetera-alexa", "VIL-ACC-035", False,
     "Billetera nacarada con colibrí, mariposas y fondo lila y azul, con el nombre Alexa.", CON_NOMBRE),
    ("billeteras", "Billetera Diana", "billetera-diana", "VIL-ACC-037", False,
     "Billetera blanca con mariposa malva, rama rosada y el nombre Diana.", CON_NOMBRE),
    # Conjuntos
    ("combos", "Conjunto Orquídeas Rosa Palo", "conjunto-orquideas-rosa-palo", "VIL-COM-039", True,
     "Bolso semicircular y tacones destalonados en rosa palo con orquídeas.", None),
    ("combos", "Conjunto Mariposa Negra", "conjunto-mariposa-negra", "VIL-COM-042", False,
     "Bandolera negra con tapa y Tacones Mariposa Negros con la misma mariposa.", None),
    ("combos", "Conjunto Pavo Real", "conjunto-pavo-real", "VIL-COM-043", False,
     "Mocasines Pavo Real y Cinturón Libélulas Celeste.", None),
    ("combos", "Conjunto Morral Colibrí Beige", "conjunto-morral-colibri-beige", "VIL-COM-041", False,
     "Morral Colibrí Beige y Tenis Colibrí Champán.", None),
    ("combos", "Conjunto Bolso y Billetera Colibríes", "conjunto-colibries-beige-billetera", "VIL-COM-040", False,
     "Bolso Beige Colibríes y Flores con billetera a juego.", None),
]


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
        ruta = CARPETA_IMG / f"{slug}.webp"
        if ruta.exists():
            foto = ImagenProducto(producto=producto, texto_alternativo=nombre)
            destino = f"productos/{slug}.webp"
            if default_storage.exists(destino):
                foto.imagen.name = destino
            else:
                with ruta.open("rb") as f:
                    foto.imagen.save(ruta.name, File(f), save=False)
            foto.save()


def revertir(apps, schema_editor):
    Producto = apps.get_model("catalogo", "Producto")
    Producto.objects.filter(slug__in=[p[2] for p in PRODUCTOS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0012_septima_tanda"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
