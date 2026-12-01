from django.contrib import admin

from catalogo.admin import miniatura

from .models import Testimonio


@admin.register(Testimonio)
class TestimonioAdmin(admin.ModelAdmin):
    list_display = ("vista_previa", "nombre", "ciudad", "resumen", "producto", "publicado", "orden")
    list_display_links = ("vista_previa", "nombre")
    list_editable = ("publicado", "orden")
    list_filter = ("publicado",)
    search_fields = ("nombre", "ciudad", "texto")
    autocomplete_fields = ("producto",)
    fields = ("nombre", "ciudad", "texto", "producto", "foto", "publicado", "orden")

    @admin.display(description="foto")
    def vista_previa(self, obj):
        return miniatura(obj.foto, 40)

    @admin.display(description="opinión")
    def resumen(self, obj):
        return obj.texto[:60] + ("…" if len(obj.texto) > 60 else "")
