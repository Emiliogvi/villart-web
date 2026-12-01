from django.urls import path
from django.views.generic import RedirectView, TemplateView

from . import views

app_name = "paginas"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path(
        "ventas-al-por-mayor/",
        TemplateView.as_view(template_name="paginas/por_mayor.html"),
        name="por_mayor",
    ),
    path("guia-de-tallas/", views.guia_tallas, name="guia_tallas"),
    path(
        "trabaja-con-nosotros/",
        TemplateView.as_view(template_name="paginas/trabaja_con_nosotros.html"),
        name="trabaja",
    ),
    # Direcciones antiguas: redirigen al catálogo nuevo para no romper enlaces.
    path("calzado/", RedirectView.as_view(url="/colecciones/calzado/", permanent=True)),
    path("calzado/todos/", RedirectView.as_view(url="/colecciones/calzado/", permanent=True)),
    path(
        "calzado/<slug:tipo>/",
        RedirectView.as_view(url="/colecciones/%(tipo)s/", permanent=True),
    ),
]
