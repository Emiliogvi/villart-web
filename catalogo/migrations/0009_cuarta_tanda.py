"""Cuarta tanda de productos (27 nov 2026).

- Reemplaza la foto de Aretes Flor Amarilla por la versión corregida.
- Agrega 13 piezas sueltas y 6 conjuntos.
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
FOTOS_CORREGIDAS = ["aretes-flor-amarilla"]

# (categoría, nombre, slug, referencia, destacado, descripción, personalizado)
PRODUCTOS = [
    # Bolsos
    ("bandoleras", "Bandolera Colibrí y Mariposa", "bandolera-colibri-y-mariposa", "VIL-BOL-033", False,
     "Bandolera blanca con tapa, cierre giratorio y asa y correa doradas. Colibrí azul en vuelo y mariposa "
     "naranja entre hojas verdes. Combina con los Tenis Colibrí y Mariposas.", False),
    ("bandoleras", "Bandolera Mariposas Vibrantes", "bandolera-mariposas-vibrantes", "VIL-BOL-035", True,
     "Bandolera negra con ribete dorado y correa tejida multicolor. Mariposas amarillas, azules y naranjas "
     "sobre hojas en azul y verde.", False),
    ("bolsos-de-mano", "Bolso Mariposas Fucsia Champán", "bolso-mariposas-fucsia-champan", "VIL-BOL-034", False,
     "Bolso champán con asa redonda trenzada y correa larga. Mariposas en fucsia y marfil con hojas turquesa.", False),
    # Calzado
    ("sandalias", "Sandalias Mariposas Vibrantes", "sandalias-mariposas-vibrantes", "VIL-CAL-034", False,
     "Sandalias negras de banda ancha y tacón bajo de madera, con mariposas amarillas, azules y naranjas. "
     "Hacen juego con la Bandolera Mariposas Vibrantes.", False),
    ("mocasines", "Mocasines Mariposas Fucsia", "mocasines-mariposas-fucsia", "VIL-CAL-037", False,
     "Mocasines champán con mariposas en fucsia y marfil y hojas turquesa. Combinan con el Bolso Mariposas "
     "Fucsia Champán.", False),
    ("tenis", "Tenis Mono Tití", "tenis-mono-titi", "VIL-CAL-036", True,
     "Tenis blancos con verde y detalles dorados. Un mono tití cabeciblanco entre hojas de selva pintado a "
     "cada lado.", False),
    ("tenis", "Tenis Colibrí y Rosas", "tenis-colibri-y-rosas", "VIL-CAL-035", False,
     "Tenis rosados con detalles caramelo y oro rosa. Colibrí y rosas pintados a los lados y en el talón.", False),
    ("tenis", "Tenis Colibrí y Orquídeas", "tenis-colibri-y-orquideas", "VIL-CAL-031", False,
     "Tenis blancos de plataforma con colibrí verde y orquídeas fucsia y moradas.", False),
    ("tenis", "Tenis Colibrí Azul", "tenis-colibri-azul", "VIL-CAL-032", False,
     "Tenis de plataforma con azul marino y dorado. Colibrí azul sobre una rama con flor coral y trazos lilas.", False),
    ("tenis", "Tenis Mariposa Pastel", "tenis-mariposa-pastel", "VIL-CAL-029", False,
     "Tenis blancos con dorado y mariposa en rosa, lila y amarillo entre ramas y flores.", False),
    ("tenis", "Tenis Mariposas Iridiscentes", "tenis-mariposas-iridiscentes", "VIL-CAL-030", False,
     "Tenis blancos de plataforma con fondo iridiscente y mariposas en dorado, rosa y azul.", False),
    ("tenis", "Tenis Dulce y Manchas", "tenis-dulce-y-manchas", "VIL-CAL-033", False,
     "Tenis blancos con los retratos de Dulce y Manchas, uno en cada pie, con huellitas sobre fondo cobrizo.", True),
    # Accesorios
    ("aretes", "Aretes Mariposa Multicolor", "aretes-mariposa-multicolor", "VIL-ACC-026", False,
     "Mariposa en lila, turquesa y amarillo con tres hojas colgantes en turquesa, rosa y marfil. Gancho dorado.", False),
    # Conjuntos
    ("combos", "Conjunto Mariposas Vibrantes", "conjunto-mariposas-vibrantes", "VIL-COM-018", True,
     "Bandolera y Sandalias Mariposas Vibrantes: cuero negro con mariposas amarillas, azules y naranjas.", False),
    ("combos", "Conjunto Mariposa Rosa", "conjunto-mariposa-rosa", "VIL-COM-019", False,
     "Bandolera Mariposa Rosa, Tenis Mariposa Pastel y Aretes Mariposa Multicolor.", False),
    ("combos", "Conjunto Hada y Mariposas Azules", "conjunto-hada-mariposas-azules", "VIL-COM-020", False,
     "Bandolera Mariposas Azules y Tenis Hada y Mariposas Azules.", False),
    ("combos", "Conjunto Bandolera Mariposa Pastel", "conjunto-bandolera-mariposa-pastel", "VIL-COM-021", False,
     "Bandolera Mariposa Pastel con tenis blancos y dorados con la misma mariposa.", False),
    ("combos", "Conjunto Orquídea Rosa", "conjunto-orquidea-rosa", "VIL-COM-022", False,
     "Bandolera Orquídea Rosa y Mocasines Orquídea Rosa.", False),
    ("combos", "Conjunto Colibrí Colorido", "conjunto-colibri-colorido", "VIL-COM-023", False,
     "Bandolera Colibrí Colorido y Tenis Colibrí Azul.", False),
]


def _reemplazar_archivo(nombre):
    origen = CARPETA_IMG / f"{nombre}.webp"
    destino = f"productos/{nombre}.webp"
    if origen.exists() and default_storage.exists(destino):
        # Sobrescribe el archivo en su lugar (sin borrarlo primero).
        with default_storage.open(destino, "wb") as salida:
            salida.write(origen.read_bytes())


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for nombre in FOTOS_CORREGIDAS:
        _reemplazar_archivo(nombre)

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
        ("catalogo", "0008_tercera_tanda"),
    ]

    operations = [
        migrations.RunPython(aplicar, revertir),
    ]
