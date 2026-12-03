from urllib.parse import quote

from django.conf import settings


def _tienda():
    """Datos de la tienda física: dirección, enlaces de mapas y horario."""
    # Dirección completa para que Google Maps y Waze la ubiquen bien.
    busqueda = quote(
        f"{settings.VILLART_DIRECCION}, {settings.VILLART_BARRIO}, "
        f"{settings.VILLART_CIUDAD}, {settings.VILLART_DEPARTAMENTO}, Colombia"
    )
    horario = [
        {"dias": dias, "horas": horas, "dias_google": dias_google, "abre": abre, "cierra": cierra}
        for dias, horas, dias_google, abre, cierra in settings.VILLART_HORARIO
    ]
    return {
        "direccion": settings.VILLART_DIRECCION,
        "barrio": settings.VILLART_BARRIO,
        "ciudad": settings.VILLART_CIUDAD,
        "departamento": settings.VILLART_DEPARTAMENTO,
        "mapa_embebido": f"https://www.google.com/maps?q={busqueda}&output=embed",
        "como_llegar": f"https://www.google.com/maps/dir/?api=1&destination={busqueda}",
        "waze": f"https://waze.com/ul?q={busqueda}&navigate=yes",
        "horario": horario,
        # Solo los días en que abre (para los datos que lee Google).
        "horario_google": [franja for franja in horario if franja["dias_google"]],
    }


def villart(request):
    return {
        "tienda": _tienda(),
        "villart_instagram": settings.VILLART_INSTAGRAM,
        "villart_whatsapp": settings.VILLART_WHATSAPP,
        "whatsapp_activo": settings.VILLART_WHATSAPP_ACTIVO,
        # Nombre del canal para los textos de los botones: «Pedir por WhatsApp» / «Pedir por Instagram».
        "canal_contacto": "WhatsApp" if settings.VILLART_WHATSAPP_ACTIVO else "Instagram",
        "contacto_url": (
            f"https://wa.me/{settings.VILLART_WHATSAPP}"
            if settings.VILLART_WHATSAPP_ACTIVO
            else settings.VILLART_INSTAGRAM_MENSAJES
        ),
    }
