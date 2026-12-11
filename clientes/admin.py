from django.contrib import admin
from .models import Cliente, EnderecoEntrega

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para Cliente.
    """

    list_display = [
        "id",
        "usuario",
        "telefone",
        "sexo",
        "cpf",
    ]

    search_fields = [
        "usuario__username",
        "usuario__first_name",
        "usuario__last_name",
        "cpf",
    ]

    list_filter = ["sexo"]

@admin.register(EnderecoEntrega)
class EnderecoEntregaAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para Endereço de entrega.
    """

    list_display = [
        "id",
        "cliente",
        "logradouro",
        "numero",
        "cidade",
        "estado",
        "cep",
    ]

    search_fields = [
        "cliente__usuario__username",
        "cidade",
        "cep",
    ]

    list_filter = ["estado", "cidade"]