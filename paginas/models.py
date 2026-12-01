from django.db import models

from catalogo.models import optimizar_imagen


class TestimonioQuerySet(models.QuerySet):
    def publicados(self):
        return self.filter(publicado=True)


class Testimonio(models.Model):
    """Opiniones reales de clientes. Se muestran en la página de inicio."""

    nombre = models.CharField(
        max_length=80,
        help_text="Como quiere aparecer la persona (ej.: «Laura M.»).",
    )
    ciudad = models.CharField(max_length=60, blank=True)
    texto = models.TextField(
        verbose_name="opinión",
        help_text="Lo que dijo la persona, con sus palabras. Pídele permiso antes de publicarlo.",
    )
    producto = models.ForeignKey(
        "catalogo.Producto",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="testimonios",
        help_text="Opcional: la pieza que compró.",
    )
    foto = models.ImageField(
        upload_to="testimonios/",
        blank=True,
        help_text="Opcional: foto de la clienta con su pieza (con su permiso).",
    )
    publicado = models.BooleanField(default=True)
    orden = models.PositiveSmallIntegerField(
        default=0,
        help_text="Los testimonios con número menor aparecen primero.",
    )
    creado = models.DateTimeField(auto_now_add=True)

    objects = TestimonioQuerySet.as_manager()

    class Meta:
        ordering = ["orden", "-creado"]

    def __str__(self):
        return f"{self.nombre}: {self.texto[:40]}"

    def save(self, *args, **kwargs):
        optimizar_imagen(self.foto, ancho_maximo=800)
        super().save(*args, **kwargs)
