from django.conf import settings


def villart(request):
    return {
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
