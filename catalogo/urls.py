from django.urls import path

from . import views

app_name = "catalogo"

urlpatterns = [
    path("buscar/", views.buscar, name="buscar"),
    path("mi-lista/", views.mi_lista, name="mi_lista"),
    path("mi-lista/datos/", views.mi_lista_datos, name="mi_lista_datos"),
    path("colecciones/todos/", views.todos, name="todos"),
    path("colecciones/<slug:slug>/", views.coleccion, name="coleccion"),
    path("producto/<slug:slug>/", views.producto, name="producto"),
]
