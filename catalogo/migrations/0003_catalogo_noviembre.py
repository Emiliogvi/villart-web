"""Agrega las piezas del catálogo de noviembre 2026 y nuevas subcategorías.

- Bolsos se divide en Bolsos de mano, Bandoleras y Morrales.
- Accesorios gana la subcategoría Aretes.
- Las fotos están en static/img/productos/ y se copian a media/ como en 0002.

Para agregar más productos, lo más fácil es el panel de administración.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img"

# (nombre, slug, categoría padre, foto de la tarjeta)
SUBCATEGORIAS = [
    ("Bolsos de mano", "bolsos-de-mano", "bolsos", "productos/bolso-colibri-y-jazmines.webp"),
    ("Bandoleras", "bandoleras", "bolsos", "productos/bandolera-colibri-dorado.webp"),
    ("Morrales", "morrales", "bolsos", "productos/morral-orquideas-y-colibri.webp"),
    ("Aretes", "aretes", "accesorios", "productos/aretes-colibri.webp"),
]

TALLER = "Pintado a mano en nuestro taller de Bucaramanga."
ENCARGO = "Lo pintamos con tu mascota, su nombre o la frase que quieras. Escríbenos y cotizamos tu diseño."

# (nombre, slug, referencia, categoría, destacado, descripción)
PRODUCTOS = [
    # Combos
    ("Conjunto Colibrí y Jazmines", "conjunto-colibri-y-jazmines", "VIL-COM-001", "combos", True,
     "Un colibrí entre jazmines blancos, pintado en el bolso y en los tenis para que combinen.\n\n"
     "Incluye bolso con asas trenzadas doradas y tenis blancos con detalles dorados."),
    ("Conjunto Mariposas", "conjunto-mariposas", "VIL-COM-002", "combos", True,
     "Mariposas de colores y ramas doradas sobre cuero gris perla, con acabados en café.\n\n"
     "Incluye bolso de mano y suecos destalonados con tacón cuadrado."),
    ("Conjunto Libélulas", "conjunto-libelulas", "VIL-COM-003", "combos", False,
     "Libélulas en tonos aguamarina y hojas finas sobre cuero blanco.\n\n"
     "Incluye bolso con asas trenzadas blancas y baletas destalonadas."),
    ("Conjunto Colibrí Dorado", "conjunto-colibri-dorado", "VIL-COM-004", "combos", False,
     "Colibrí y mariposa en ocres y dorados.\n\n"
     "Incluye bandolera dorada con correa tejida y tenis blancos con dorado."),
    ("Conjunto Gato Lavanda", "conjunto-gato-lavanda", "VIL-COM-005", "combos", False,
     "Un gatito mirando al cielo entre pinceladas lila y verde limón.\n\n"
     "Incluye bandolera con borde morado y tenis de plataforma lavanda."),
    ("Conjunto Koala «July»", "conjunto-koala-july", "VIL-COM-006", "combos", False,
     "Koala azul entre bambú, con el nombre de quien lo lleva.\n\n"
     "Incluye bandolera lila con correa tejida y tenis de plataforma. " + ENCARGO),
    ("Conjunto Jack", "conjunto-jack", "VIL-COM-007", "combos", False,
     "El retrato de Jack, un beagle, pintado en tres piezas con su nombre.\n\n"
     "Incluye morral, bolso de mano y tenis dorados. " + ENCARGO),
    ("Conjunto Lucas y Morita", "conjunto-lucas-y-morita", "VIL-COM-008", "combos", True,
     "Dos hermanos peludos retratados juntos en el bolso y por separado en cada tenis.\n\n"
     "Incluye bolso plateado con asas trenzadas y tenis plateados. " + ENCARGO),
    # Bolsos
    ("Bolso Colibrí y Jazmines", "bolso-colibri-y-jazmines", "VIL-BOL-001", "bolsos-de-mano", False,
     "Bolso blanco con colibrí, mariposas y un jardín de jazmines. Asas trenzadas doradas y argollas para correa."),
    ("Bandolera Colibrí Dorado", "bandolera-colibri-dorado", "VIL-BOL-002", "bandoleras", False,
     "Bandolera marfil con colibrí y mariposa en tonos miel. Correa tejida ajustable y herrajes dorados."),
    ("Bandolera Clifford", "bandolera-clifford", "VIL-BOL-003", "bandoleras", False,
     "Un homenaje a Clifford, con alas de ángel, su nombre y una frase para recordarlo. Correa tejida en azules.\n\n" + ENCARGO),
    ("Morral Orquídeas y Colibrí", "morral-orquideas-y-colibri", "VIL-BOL-004", "morrales", True,
     "Morral beige con orquídeas, colibrí, libélulas y mariposas en el bolsillo frontal. Asa y ribetes azules."),
    ("Morral Delfín", "morral-delfin", "VIL-BOL-005", "morrales", False,
     "Un delfín saltando entre olas y corales dorados sobre cuero negro con ribete dorado."),
    # Calzado
    ("Tenis Colibrí y Jazmines", "tenis-colibri-y-jazmines", "VIL-CAL-003", "tenis", False,
     "Colibrí, mariposas y jazmines pintados a los lados. Blancos con detalles dorados."),
    ("Baletas Libélulas", "baletas-libelulas", "VIL-CAL-004", "baletas", False,
     "Baletas blancas destalonadas con libélulas y hojas finas. Hebilla dorada y tacón bajo en madera."),
    ("Suecos Mariposas", "suecos-mariposas", "VIL-CAL-005", "suecos", False,
     "Suecos gris perla con mariposas de colores y ramas doradas. Correa en cuero café y tacón cuadrado."),
    # Aretes
    ("Aretes Colibrí", "aretes-colibri", "VIL-ACC-001", "aretes", True,
     "Colibríes de colores en cuero pintado, con plumas colgantes en turquesa, fucsia y café."),
    ("Aretes Colibríes Gemelos", "aretes-colibries-gemelos", "VIL-ACC-002", "aretes", False,
     "Dos colibríes frente a frente por arete, con plumas que se mueven al caminar."),
    ("Aretes Orquídea", "aretes-orquidea", "VIL-ACC-003", "aretes", False,
     "Orquídea en fucsia y morado con hojas verdes, cuero pintado y cosido, con óvalo dorado."),
    ("Aretes Pajaritos", "aretes-pajaritos", "VIL-ACC-004", "aretes", False,
     "Pajaritos multicolor posados en su rama, en cuero pintado y cosido con gancho dorado."),
]


def _copiar_imagen(campo, ruta_relativa):
    ruta = CARPETA_IMG / ruta_relativa
    destino = f"{campo.field.upload_to}{ruta.name}"
    if campo.storage.exists(destino):
        campo.name = destino
    elif ruta.exists():
        with ruta.open("rb") as archivo:
            campo.save(ruta.name, File(archivo), save=False)


def crear_datos(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for orden, (nombre, slug, padre_slug, imagen) in enumerate(SUBCATEGORIAS, start=1):
        if Categoria.objects.filter(slug=slug).exists():
            continue
        padre = Categoria.objects.filter(slug=padre_slug).first()
        if padre is None:
            continue
        sub = Categoria(nombre=nombre, slug=slug, orden=orden, padre=padre)
        _copiar_imagen(sub.imagen, imagen)
        sub.save()

    for nombre, slug, referencia, categoria_slug, destacado, descripcion in PRODUCTOS:
        categoria = Categoria.objects.filter(slug=categoria_slug).first()
        if categoria is None or Producto.objects.filter(slug=slug).exists():
            continue
        producto = Producto.objects.create(
            nombre=nombre,
            slug=slug,
            referencia=referencia,
            categoria=categoria,
            descripcion=f"{descripcion}\n\n{TALLER}",
            estado="por_encargo",
            activo=True,
            destacado=destacado,
        )
        foto = ImagenProducto(producto=producto, texto_alternativo=nombre)
        _copiar_imagen(foto.imagen, f"productos/{slug}.webp")
        foto.save()


def borrar_datos(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    Producto.objects.filter(slug__in=[p[1] for p in PRODUCTOS]).delete()
    Categoria.objects.filter(slug__in=[s[1] for s in SUBCATEGORIAS], productos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0002_datos_iniciales"),
    ]

    operations = [
        migrations.RunPython(crear_datos, borrar_datos),
    ]
