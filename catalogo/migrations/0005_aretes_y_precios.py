"""Ajustes del catálogo (27 nov 2026).

- Reemplaza las fotos corregidas: Bandolera y Conjunto Colibrí Dorado
  (firma "Villart") y Aretes Colibrí.
- Quita Bandolera Clifford y Aretes Colibríes Gemelos.
- Agrega 13 aretes nuevos.
- Precios: aretes $35.000, tenis $220.000, portapasaportes $120.000.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations

CARPETA_IMG = Path(settings.BASE_DIR) / "static" / "img"
TALLER = "Pintado a mano en nuestro taller de Bucaramanga."

FOTOS_CORREGIDAS = ["bandolera-colibri-dorado", "conjunto-colibri-dorado", "aretes-colibri"]
QUITAR = ["bandolera-clifford", "aretes-colibries-gemelos"]
PRECIOS = {"aretes": 35000, "tenis": 220000, "portapasaportes": 120000}

# (nombre, slug, referencia, destacado, descripción)
ARETES_NUEVOS = [
    ("Aretes Colibrí Esmeralda", "aretes-colibri-esmeralda", "VIL-ACC-009", True,
     "Colibrí verde esmeralda con pecho dorado y garganta fucsia. Hojas colgantes en mostaza, fucsia y morado, con aro dorado."),
    ("Aretes Colibríes Mostaza", "aretes-colibries-mostaza", "VIL-ACC-010", False,
     "Dos colibríes mostaza que se encuentran en un beso, con hojas en bronce, fucsia y marfil. Aro dorado."),
    ("Aretes Colibrí Turquesa", "aretes-colibri-turquesa", "VIL-ACC-011", False,
     "Colibrí turquesa con alas en azul, y plumas en azul noche, mostaza, café y rosa. Aro dorado."),
    ("Aretes Colibrí Turquesa y Fucsia", "aretes-colibri-turquesa-fucsia", "VIL-ACC-012", False,
     "Colibrí turquesa con alas doradas y garganta fucsia, con hojas en mostaza, fucsia y turquesa. Aro dorado."),
    ("Aretes Flor Dorada", "aretes-flor-dorada", "VIL-ACC-013", False,
     "Flor de cuero dorado con centro rojo y dos hojas largas en rojo metalizado. Topo dorado."),
    ("Aretes Flor Champán", "aretes-flor-champan", "VIL-ACC-014", False,
     "Flor de cuero champán con centro tejido en rojo y amarillo. Barra dorada."),
    ("Aretes Flor Azul Marino", "aretes-flor-azul", "VIL-ACC-015", False,
     "Flor de cuero azul marino con piedra roja y bolitas amarillas. Barra dorada."),
    ("Aretes Flor Roja", "aretes-flor-roja", "VIL-ACC-016", True,
     "Margarita de cuero rojo con pétalos en capas y centro texturizado, con topo tejido en marfil."),
    ("Aretes Girasol Mostaza", "aretes-girasol-mostaza", "VIL-ACC-017", False,
     "Girasol de cuero mostaza con flecos marfil y centro de bolitas, con topo tejido."),
    ("Aretes Filigrana Turquesa", "aretes-filigrana-turquesa", "VIL-ACC-018", False,
     "Abanico de pétalos turquesa con medallón de filigrana dorada y piedras amarillas."),
    ("Aretes Corazón y Hoja", "aretes-corazon-verde", "VIL-ACC-019", False,
     "Corazón martillado dorado, medallón tejido con bolitas amarillas y hoja de cuero verde."),
    ("Aretes Hoja Fucsia", "aretes-hoja-fucsia", "VIL-ACC-020", False,
     "Hoja calada de cuero fucsia con líneas doradas y gancho dorado. Livianos para todos los días."),
    ("Aretes Hoja Bronce", "aretes-hoja-bronce", "VIL-ACC-021", False,
     "Hoja de cuero bronce con nervio dorado, cadena y piedra rosada. Óvalo dorado."),
]


def _reemplazar_archivo(nombre):
    origen = CARPETA_IMG / "productos" / f"{nombre}.webp"
    if not origen.exists():
        return
    for carpeta in ("productos/", "categorias/"):
        destino = f"{carpeta}{nombre}.webp"
        if default_storage.exists(destino):
            default_storage.delete(destino)
            with origen.open("rb") as archivo:
                default_storage.save(destino, File(archivo))


def aplicar(apps, schema_editor):
    Categoria = apps.get_model("catalogo", "Categoria")
    Producto = apps.get_model("catalogo", "Producto")
    ImagenProducto = apps.get_model("catalogo", "ImagenProducto")

    for nombre in FOTOS_CORREGIDAS:
        _reemplazar_archivo(nombre)

    Producto.objects.filter(slug__in=QUITAR).delete()

    aretes = Categoria.objects.filter(slug="aretes").first()
    if aretes:
        for nombre, slug, referencia, destacado, descripcion in ARETES_NUEVOS:
            if Producto.objects.filter(slug=slug).exists():
                continue
            producto = Producto.objects.create(
                nombre=nombre, slug=slug, referencia=referencia, categoria=aretes,
                descripcion=f"{descripcion}\n\n{TALLER}", estado="por_encargo",
                activo=True, destacado=destacado,
            )
            foto = ImagenProducto(producto=producto, texto_alternativo=nombre)
            ruta = CARPETA_IMG / "productos" / f"{slug}.webp"
            if ruta.exists():
                destino = f"productos/{slug}.webp"
                if default_storage.exists(destino):
                    foto.imagen.name = destino
                else:
                    with ruta.open("rb") as archivo:
                        foto.imagen.save(ruta.name, File(archivo), save=False)
                foto.save()

    for categoria_slug, precio in PRECIOS.items():
        Producto.objects.filter(categoria__slug=categoria_slug).update(precio=precio)


class Migration(migrations.Migration):
    dependencies = [
        ("catalogo", "0004_catalogo_piezas_sueltas"),
    ]

    operations = [
        migrations.RunPython(aplicar, migrations.RunPython.noop),
    ]
