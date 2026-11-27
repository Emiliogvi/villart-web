from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from django.db import models
from django.urls import reverse
from PIL import Image, ImageOps

# Las fotos que sube el admin se reducen a este ancho máximo y se guardan en
# WebP, así una foto de celular de 4 MB queda en unos 150–300 KB.
ANCHO_MAXIMO_FOTO = 1600


def optimizar_imagen(campo, ancho_maximo=ANCHO_MAXIMO_FOTO):
    """Reduce y convierte a WebP una imagen recién subida (aún sin guardar)."""
    if not campo or getattr(campo, "_committed", True):
        return

    campo.seek(0)
    with Image.open(campo) as original:
        foto = ImageOps.exif_transpose(original)
        if foto.mode not in ("RGB", "RGBA"):
            foto = foto.convert("RGBA" if "A" in foto.getbands() else "RGB")
        foto.thumbnail((ancho_maximo, ancho_maximo * 2))
        salida = BytesIO()
        foto.save(salida, "WEBP", quality=82, method=6)

    nombre = Path(campo.name).with_suffix(".webp").name
    campo.save(nombre, ContentFile(salida.getvalue()), save=False)


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    padre = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        related_name="subcategorias",
        blank=True,
        null=True,
        verbose_name="categoría superior",
    )
    descripcion = models.TextField(
        blank=True,
        verbose_name="descripción",
        help_text="Texto corto que aparece debajo del título de la colección.",
    )
    imagen = models.ImageField(
        upload_to="categorias/",
        blank=True,
        help_text="Foto de la tarjeta. Si la dejas vacía se usa la foto por defecto.",
    )
    orden = models.PositiveSmallIntegerField(
        default=0,
        help_text="Las categorías con número menor aparecen primero.",
    )

    class Meta:
        ordering = ["orden", "nombre"]
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

    def __str__(self):
        if self.padre_id:
            return f"{self.padre} › {self.nombre}"
        return self.nombre

    def get_absolute_url(self):
        return reverse("catalogo:coleccion", args=[self.slug])

    def save(self, *args, **kwargs):
        optimizar_imagen(self.imagen, ancho_maximo=1000)
        super().save(*args, **kwargs)


class ProductoQuerySet(models.QuerySet):
    def publicados(self):
        return self.filter(activo=True)


class Producto(models.Model):
    class Estado(models.TextChoices):
        DISPONIBLE = "disponible", "Disponible"
        POR_ENCARGO = "por_encargo", "Por encargo"
        AGOTADO = "agotado", "Agotado"

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="productos",
        verbose_name="categoría",
    )
    nombre = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True)
    referencia = models.CharField(max_length=40, unique=True)
    descripcion = models.TextField(blank=True, verbose_name="descripción")
    precio = models.PositiveIntegerField(
        blank=True,
        null=True,
        verbose_name="precio en COP",
        help_text="Déjalo vacío para mostrar «Precio a consultar».",
    )
    estado = models.CharField(
        max_length=12,
        choices=Estado.choices,
        default=Estado.POR_ENCARGO,
    )
    activo = models.BooleanField(default=False, verbose_name="publicado")
    destacado = models.BooleanField(
        default=False,
        help_text="Los productos destacados aparecen primero.",
    )
    creado = models.DateTimeField(auto_now_add=True, null=True)

    objects = ProductoQuerySet.as_manager()

    class Meta:
        ordering = ["-destacado", "nombre"]

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse("catalogo:producto", args=[self.slug])

    @property
    def imagen_principal(self):
        imagenes = list(self.imagenes.all())
        return imagenes[0] if imagenes else None


class ImagenProducto(models.Model):
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="imagenes",
    )
    imagen = models.ImageField(upload_to="productos/")
    texto_alternativo = models.CharField(
        max_length=160,
        blank=True,
        help_text="Describe la foto (ej.: «Baletas rojas con colibríes pintados»).",
    )
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["orden", "pk"]
        verbose_name = "imagen de producto"
        verbose_name_plural = "imágenes de producto"

    def __str__(self):
        return f"{self.producto} · foto {self.orden}"

    def save(self, *args, **kwargs):
        optimizar_imagen(self.imagen)
        super().save(*args, **kwargs)
