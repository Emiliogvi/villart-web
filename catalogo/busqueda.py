"""Búsqueda de productos por nombre, referencia, categoría o descripción.

El catálogo tiene unos cientos de piezas, así que se filtra en Python: así la
búsqueda ignora tildes y mayúsculas («colibri» encuentra «Colibrí») y acepta
la referencia escrita de cualquier forma («cal 66», «VIL-CAL-066», «cal066»).
"""
import re
import unicodedata


def normalizar(texto):
    sin_tildes = unicodedata.normalize("NFKD", texto or "")
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).lower()


def compactar(texto):
    """Quita espacios, guiones y ceros a la izquierda de los números: «VIL-CAL-066» → «vilcal66»."""
    solo_letras_y_numeros = re.sub(r"[^a-z0-9]", "", normalizar(texto))
    return re.sub(r"(?<![0-9])0+(?=[0-9])", "", solo_letras_y_numeros)


def _texto_del_producto(producto):
    categoria = producto.categoria
    partes = [producto.nombre, producto.referencia, categoria.nombre, producto.descripcion]
    if categoria.padre_id:
        partes.append(categoria.padre.nombre)
    return normalizar(" ".join(partes))


def buscar(productos, consulta):
    """Devuelve los productos que contienen todas las palabras de la consulta."""
    palabras = normalizar(consulta).split()
    if not palabras:
        return []

    resultados = []
    for producto in productos:
        texto = _texto_del_producto(producto)
        referencia = compactar(producto.referencia)
        if all(p in texto or (compactar(p) and compactar(p) in referencia) for p in palabras):
            resultados.append(producto)

    # Primero las piezas cuyo nombre contiene todas las palabras («tenis mariposa»
    # muestra los tenis antes que un conjunto que solo los menciona en la descripción).
    def en_el_nombre(producto):
        nombre = normalizar(producto.nombre)
        return sum(p in nombre for p in palabras)

    return sorted(resultados, key=en_el_nombre, reverse=True)


def referencia_exacta(productos, consulta):
    """Si la consulta es exactamente una referencia («VIL-CAL-066» o «cal-66»), devuelve ese producto."""
    buscada = compactar(consulta)
    if len(buscada) < 4:
        return None
    for producto in productos:
        referencia = compactar(producto.referencia)
        if buscada == referencia or (buscada.isalnum() and "vil" + buscada == referencia):
            return producto
    return None
