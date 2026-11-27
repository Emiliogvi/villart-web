"""Segunda tanda del catálogo de noviembre 2026.

- Piezas que se venden sueltas (bolsos, bandoleras, morrales, tenis).
- Nueva subcategoría Accesorios › Portapasaportes.
- Los conjuntos de la 0003 ganan fotos extra de cada pieza para la galería.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img"

SUBCATEGORIAS = [
    ("Portapasaportes", "portapasaportes", "accesorios", "productos/portapasaporte-rojo-colibries.webp"),
]

TALLER = "Pintado a mano en nuestro taller de Bucaramanga."
ENCARGO = "Lo pintamos con tu mascota, su nombre o la frase que quieras. Escríbenos y cotizamos tu diseño."

# (nombre, slug, referencia, categoría, destacado, descripción, fotos extra)
PRODUCTOS = [
    # Bolsos de mano
    ("Bolso Libélulas", "bolso-libelulas", "VIL-BOL-011", "bolsos-de-mano", False,
     "Bolso blanco con libélulas aguamarina y hojas finas. Asas trenzadas, herrajes dorados y correa para llevar cruzado.", []),
    ("Bolso Mariposas", "bolso-mariposas", "VIL-BOL-015", "bolsos-de-mano", False,
     "Bolso semicircular gris perla con mariposas de colores, girasoles y ramas doradas. Asas en cuero café.", []),
    ("Bolso Jack", "bolso-jack", "VIL-BOL-012", "bolsos-de-mano", False,
     "Bolso de solapa con el retrato de Jack, cierre giratorio dorado y asa dorada.\n\n" + ENCARGO, []),
    ("Bolso Tres Gatos", "bolso-tres-gatos", "VIL-BOL-013", "bolsos-de-mano", True,
     "Tres gatos retratados juntos en un bolso blanco con asas trenzadas doradas y correa larga.\n\n" + ENCARGO, []),
    ("Bolso Lucas y Morita", "bolso-lucas-y-morita", "VIL-BOL-014", "bolsos-de-mano", False,
     "Bolso plateado con los retratos de Lucas y Morita, asas trenzadas y correa tejida.\n\n" + ENCARGO, []),
    # Bandoleras
    ("Bandolera Gato Lavanda", "bandolera-gato-lavanda", "VIL-BOL-006", "bandoleras", False,
     "Bandolera con borde morado y un gatito tricolor entre pinceladas lila y verde limón. Correa de mano tejida.", []),
    ("Bandolera Koala «July»", "bandolera-koala-july", "VIL-BOL-007", "bandoleras", False,
     "Bandolera lila con un koala azul entre bambú y el nombre July. Correa tejida ajustable.\n\n" + ENCARGO, []),
    ("Bandolera Dos Gatos", "bandolera-dos-gatos", "VIL-BOL-008", "bandoleras", False,
     "Dos gatos acurrucados sobre un fondo azul, con ribete azul y correa tejida.\n\n" + ENCARGO, []),
    ("Bandolera Luky", "bandolera-luky", "VIL-BOL-009", "bandoleras", False,
     "El retrato de Luky con sus huellas, ribete azul y correa tejida en azules y café.\n\n" + ENCARGO, []),
    ("Bandolera Coco, Mocca y Tequila", "bandolera-coco-mocca-tequila", "VIL-BOL-010", "bandoleras", True,
     "Tres pomeranias con pañoletas corriendo por el pasto, cada uno con su nombre. Correa tejida de colores.\n\n" + ENCARGO, []),
    # Morrales
    ("Morral Oso de Anteojos", "morral-oso-de-anteojos", "VIL-BOL-017", "morrales", True,
     "Morral negro con un oso de anteojos entre frailejones del páramo, en el bolsillo frontal.", []),
    ("Morral Jack", "morral-jack", "VIL-BOL-016", "morrales", False,
     "Morral blanco con ribete champán y el retrato de Jack en el bolsillo frontal.\n\n" + ENCARGO, []),
    # Calzado
    ("Tenis Gato Lavanda", "tenis-gato-lavanda", "VIL-CAL-006", "tenis", False,
     "Tenis de plataforma lavanda con un gatito tricolor pintado en cada lado.", []),
    ("Tenis Colibrí Dorado", "tenis-colibri-dorado", "VIL-CAL-007", "tenis", False,
     "Tenis blancos y dorados con colibrí, mariposa y flores en tonos miel.", []),
    ("Tenis Lucas y Morita", "tenis-lucas-y-morita", "VIL-CAL-008", "tenis", False,
     "Tenis blancos y plateados con Lucas en uno y Morita en el otro.\n\n" + ENCARGO, []),
    # Accesorios
    ("Portapasaporte Rojo Colibríes", "portapasaporte-rojo-colibries", "VIL-ACC-005", "portapasaportes", True,
     "Portapasaporte rojo con dos colibríes y flores amarillas. Por dentro tiene ranuras para tarjetas y la frase «¡Feliz viaje!».",
     ["portapasaporte-rojo-colibries-abierto"]),
    ("Portapasaporte Plateado Colibrí", "portapasaporte-plateado-colibri", "VIL-ACC-006", "portapasaportes", False,
     "Portapasaporte plateado con un colibrí verde y flores rosadas.", []),
    ("Portapasaporte Blanco Colibrí", "portapasaporte-blanco-colibri", "VIL-ACC-007", "portapasaportes", False,
     "Portapasaporte blanco con un colibrí multicolor y ramas de flores rosadas.", []),
    ("Aretes Orquídea Amarilla", "aretes-orquidea-amarilla", "VIL-ACC-008", "aretes", False,
     "Orquídea amarilla con labio fucsia y hojas verdes, en cuero pintado y cosido con óvalo dorado.", []),
]

# Fotos extra para la galería de cada conjunto (se agregan después de la principal).
FOTOS_CONJUNTOS = {
    "conjunto-colibri-y-jazmines": ["bolso-colibri-y-jazmines", "tenis-colibri-y-jazmines"],
    "conjunto-mariposas": ["bolso-mariposas", "suecos-mariposas"],
    "conjunto-libelulas": ["bolso-libelulas", "baletas-libelulas"],
    "conjunto-colibri-dorado": ["bandolera-colibri-dorado", "tenis-colibri-dorado"],
    "conjunto-gato-lavanda": ["bandolera-gato-lavanda", "tenis-gato-lavanda"],
    "conjunto-koala-july": ["bandolera-koala-july"],
    "conjunto-jack": ["morral-jack", "bolso-jack"],
    "conjunto-lucas-y-morita": ["bolso-lucas-y-morita", "tenis-lucas-y-morita"],
}


def _copiar_imagen(campo, ruta_relativa):
    ruta = CARPETA_IMG / ruta_relativa
    destino = f"{campo.field.upload_to}{ruta.name}"
    if campo.storage.exists(destino):
        campo.name = destino
    elif ruta.exists():
        with ruta.open("rb") as archivo:
            campo.save(ruta.name, File(archivo), save=False)


def _agregar_foto(ImagenProducto, producto, nombre_archivo, orden, texto):
    foto = ImagenProducto(producto=producto, orden=orden, texto_alternativo=texto)
    _copiar_imagen(foto.imagen, f"productos/{nombre_archivo}.webp")
    if foto.imagen:
        foto.save()


def crear_datos(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for nombre, slug, padre_slug, imagen in SUBCATEGORIAS:
        padre = Categoria.objects.filter(slug=padre_slug).first()
        if padre is None or Categoria.objects.filter(slug=slug).exists():
            continue
        orden = Categoria.objects.filter(padre=padre).count() + 1
        sub = Categoria(nombre=nombre, slug=slug, orden=orden, padre=padre)
        _copiar_imagen(sub.imagen, imagen)
        sub.save()

    for nombre, slug, referencia, categoria_slug, destacado, descripcion, extras in PRODUCTOS:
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
        _agregar_foto(ImagenProducto, producto, slug, 0, nombre)
        for orden, extra in enumerate(extras, start=1):
            _agregar_foto(ImagenProducto, producto, extra, orden, f"{nombre} · detalle")

    for slug, fotos in FOTOS_CONJUNTOS.items():
        conjunto = Producto.objects.filter(slug=slug).first()
        if conjunto is None or conjunto.imagenes.count() > 1:
            continue  # no existe o ya tiene galería
        for orden, archivo in enumerate(fotos, start=1):
            texto = archivo.replace("-", " ").capitalize()
            _agregar_foto(ImagenProducto, conjunto, archivo, orden, texto)


def borrar_datos(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")
    Producto.objects.filter(slug__in=[p[1] for p in PRODUCTOS]).delete()
    ImagenProducto.objects.filter(producto__slug__in=FOTOS_CONJUNTOS, orden__gt=0).delete()
    Categoria.objects.filter(slug__in=[s[1] for s in SUBCATEGORIAS], productos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0003_catalogo_noviembre"),
    ]

    operations = [
        migrations.RunPython(crear_datos, borrar_datos),
    ]
