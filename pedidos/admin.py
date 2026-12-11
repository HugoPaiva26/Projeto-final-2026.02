from django.contrib import admin
from .models import Pedido, ItemPedido


class ItemPedidoInline(admin.TabularInline):
    """
    Exibe e permite cadastrar itens dentro da página do Pedido.

    TabularInline mostra os itens em formato de tabela.
    """

    model = ItemPedido
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para Pedido.
    """

    list_display = [
        "id",
        "cliente",
        "status",
        "endereco_entrega",
        "criado_em",
        "total_pedido",
    ]

    list_filter = ["status", "criado_em"]

    search_fields = [
        "cliente__usuario__username",
        "cliente__usuario__first_name",
        "cliente__usuario__last_name",
    ]

    inlines = [ItemPedidoInline]

    readonly_fields = ["criado_em", "atualizado_em"]