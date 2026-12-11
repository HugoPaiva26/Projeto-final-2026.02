from django.urls import path
from . import views

app_name = "clientes"

urlpatterns = [
    path("perfil/", views.perfil, name="perfil"),
    path("registro/", views.registro, name="registro"),
    path("perfil/editar/", views.editar_perfil, name="editar_perfil"),

    path(
        "enderecos/cadastrar/",
        views.cadastrar_endereco,
        name="cadastrar_endereco"
    ),

    path(
        "enderecos/<int:pk>/editar/",
        views.editar_endereco,
        name="editar_endereco"
    ),
]