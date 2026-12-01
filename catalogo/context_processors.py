from django.conf import settings


def villart(request):
    return {
        "villart_instagram": settings.VILLART_INSTAGRAM,
        "villart_whatsapp": settings.VILLART_WHATSAPP,
    }
