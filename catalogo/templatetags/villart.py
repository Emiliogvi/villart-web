import os
from urllib.parse import quote

from django import template
from django.conf import settings
from django.contrib.staticfiles import finders
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def static_version(ruta):
    """Como {% static %}, pero agrega ?v=<fecha del archivo>.

    Así, cuando se sube un CSS o JS nuevo, la dirección cambia y los navegadores
    descargan la versión nueva en vez de usar la vieja que tenían guardada.
    """
    url = static(ruta)
    archivo = finders.find(ruta)
    if archivo:
        return f"{url}?v={int(os.path.getmtime(archivo))}"
    return url


@register.simple_tag
def whatsapp_url(mensaje="Hola, Villart. Quisiera consultar sobre sus creaciones."):
    """Enlace de WhatsApp con el número configurado en settings.VILLART_WHATSAPP.

    Si settings.VILLART_WHATSAPP_ACTIVO es False (WhatsApp bloqueado), lleva a los
    mensajes directos de Instagram. Instagram no permite dejar el mensaje escrito,
    así que en ese caso el texto se ignora.
    """
    if not settings.VILLART_WHATSAPP_ACTIVO:
        return settings.VILLART_INSTAGRAM_MENSAJES
    return f"https://wa.me/{settings.VILLART_WHATSAPP}?text={quote(mensaje)}"


@register.filter
def pesos(valor):
    """180000 -> «$ 180.000»."""
    if valor in (None, ""):
        return ""
    return "$ " + f"{int(valor):,}".replace(",", ".")
