from urllib.parse import quote

from django import template
from django.conf import settings

register = template.Library()


@register.simple_tag
def whatsapp_url(mensaje="Hola, Villart. Quisiera consultar sobre sus creaciones."):
    """Enlace de WhatsApp con el número configurado en settings.VILLART_WHATSAPP."""
    return f"https://wa.me/{settings.VILLART_WHATSAPP}?text={quote(mensaje)}"


@register.filter
def pesos(valor):
    """180000 -> «$ 180.000»."""
    if valor in (None, ""):
        return ""
    return "$ " + f"{int(valor):,}".replace(",", ".")
