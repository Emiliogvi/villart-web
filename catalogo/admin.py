from django.contrib import admin
from django.utils.html import format_html

from .models import Categoria, ImagenProducto, Producto

admin.site.site_header = "Administración Villart"
admin.site.site_title = "Villart"
admin.site.index_title = "Catálogo de la tienda"


def miniatura(imagen, alto=60):
    if not imagen:
        return "—"
    return format_html(
        '<img src="{}" alt="" style="height:{}px;width:auto;border-radius:4px">',
        imagen.url,
        alto,
    )


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "padre", "orden", "vista_previa")
    list_editable = ("orden",)
    list_filter = ("padre",)
    search_fields = ("nombre",)
    prepopulated_fields = {"slug": ("nombre",)}

    @admin.display(description="foto")
    def vista_previa(self, obj):
        return miniatura(obj.imagen, 40)


class ImagenProductoInline(admin.TabularInline):
    model = ImagenProducto
    extra = 1
    fields = ("vista_previa", "imagen", "texto_alternativo", "orden")
    readonly_fields = ("vista_previa",)

    @admin.display(description="vista previa")
    def vista_previa(self, obj):
        return miniatura(obj.imagen, 80)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        "vista_previa",
        "nombre",
        "referencia",
        "categoria",
        "precio",
        "estado",
        "activo",
        "destacado",
    )
    list_display_links = ("vista_previa", "nombre")
    list_editable = ("precio", "estado", "activo", "destacado")
    list_filter = ("categoria", "estado", "activo", "destacado")
    search_fields = ("nombre", "referencia", "descripcion")
    prepopulated_fields = {"slug": ("nombre",)}
    autocomplete_fields = ("categoria",)
    inlines = [ImagenProductoInline]
    fieldsets = (
        (None, {"fields": ("nombre", "slug", "referencia", "categoria")}),
        ("Venta", {"fields": ("precio", "estado", "activo", "destacado")}),
        ("Detalle", {"fields": ("descripcion",)}),
    )

    @admin.display(description="foto")
    def vista_previa(self, obj):
        principal = obj.imagen_principal
        return miniatura(principal.imagen if principal else None, 50)

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("imagenes")
