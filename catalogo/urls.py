from django.urls import path

from . import views

app_name = "catalogo"

urlpatterns = [
    path("colecciones/todos/", views.todos, name="todos"),
    path("colecciones/<slug:slug>/", views.coleccion, name="coleccion"),
    path("producto/<slug:slug>/", views.producto, name="producto"),
]
