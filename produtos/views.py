
from django.shortcuts import get_object_or_404, render

from .models import Produto


def inicio(request):
    destaques = Produto.objects.filter(quantidade_estoque__gt=0)[:3]
    return render(request, "paginas/index.html", {
        "destaques": destaques,
        "pagina": "inicio",
    })


def catalogo(request):
    produtos = Produto.objects.select_related("categoria").all()
    return render(request, "produtos/lista_produtos.html", {
        "produtos": produtos,
        "pagina": "catalogo",
    })


def detalhe(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    return render(request, "produtos/produto_detail.html", {
        "produto": produto,
        "pagina": "catalogo",
    })
