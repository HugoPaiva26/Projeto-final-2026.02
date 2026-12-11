from django.urls import path
from . import views

app_name = 'pedidos'

urlpatterns = [
    path('carrinho/', views.carrinho, name='carrinho'),

    path(
        "carrinho/finalizar/",
        views.carrinho,
        {"finalizar": True},
        name="finalizar",
    ),


path(
    "carrinho/adicionar/<int:produto_id>/",
    views.adicionar_ao_carrinho,
    name="adicionar_ao_carrinho",
),

path(
    "carrinho/atualizar/<int:produto_id>/",
    views.atualizar_carrinho,
    name="atualizar_carrinho",
),
path(
    "carrinho/remover/<int:produto_id>/",
    views.remover_do_carrinho,
    name="remover_do_carrinho",
),
]