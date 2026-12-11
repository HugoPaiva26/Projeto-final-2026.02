# produtos/admin.py

from django.contrib import admin

from .models import (
    Categoria,
    ComentarioAvaliacao,
    Produto,
    Time,
)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para Categoria.
    """

    # Colunas exibidas na listagem.
    list_display = ["id", "nome", "descricao"]

    # Campos pesquisáveis na caixa de busca.
    search_fields = ["nome", "descricao"]

    # Ordenação padrão da listagem.
    ordering = ["nome"]

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para Produto.
    """

    list_display = [
        "id",
        "nome",
        "categoria",
        "preco",
        "quantidade_estoque",
        "criado_em",
    ]

    # Filtros laterais no Admin.
    list_filter = ["categoria", "criado_em"]

    # Permite pesquisar por nome do produto e nome da categoria.
    # O duplo underscore atravessa relacionamentos.
    search_fields = ["nome", "categoria__nome"]

    # Campos que não podem ser alterados manualmente.
    readonly_fields = ["criado_em", "atualizado_em"]

@admin.register(ComentarioAvaliacao)
class ComentarioAvaliacaoAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para avaliações.
    """

    list_display = [
        "id",
        "produto",
        "cliente",
        "nota",
        "criado_em",
    ]

    list_filter = ["nota", "criado_em"]

    search_fields = [
        "produto__nome",
        "cliente__usuario__username",
        "texto",
    ]


# Registro simples, útil quando não há personalização necessária.
# admin.site.register(ItemPedido)

@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):

    list_display = ["nome"]
    search_fields = ["nome"]
    ordering = ["nome"]
