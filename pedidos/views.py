from django.db import transaction
from django.db.models import F

from .models import ItemPedido, Pedido

from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from produtos.models import Produto

from django.contrib.auth.views import redirect_to_login

from clientes.models import Cliente
# Create your views here.

class EstoqueInsuficiente(Exception):
    pass

def carrinho(request, finalizar=False):
    if finalizar and not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())

    quantidades = request.session.get("carrinho", {})
    produtos = Produto.objects.filter(pk__in=quantidades.keys())

    itens = []
    subtotal = 0

    for produto in produtos:
        quantidade = quantidades[str(produto.pk)]
        subtotal_item = produto.preco * quantidade

        itens.append({
            "produto": produto,
            "quantidade": quantidade,
            "subtotal": subtotal_item,
        })
        subtotal += subtotal_item

    contexto = {"itens": itens, "subtotal": subtotal}

    if finalizar:
        if not itens:
            return redirect("pedidos:carrinho")

        cliente = get_object_or_404(Cliente, usuario=request.user)
        enderecos = cliente.enderecos_entrega.all()
        contexto["enderecos"] = enderecos

        if request.method == "POST":
            endereco_id = request.POST.get("endereco_id")

            endereco = next(
                (endereco for endereco in enderecos if str(endereco.pk) == endereco_id),
                None,
            )

            if endereco is None:
                contexto["erro"] = "Selecione um endereço de entrega da sua conta."
                return render(request, "carrinho/finalizar.html", contexto)

            if len(itens) != len(quantidades):
                contexto["erro"] = "Um produto do carrinho não está mais disponível."
                return render(request, "carrinho/finalizar.html", contexto)

            try:
                with transaction.atomic():
                    pedido = Pedido.objects.create(
                        cliente=cliente,
                        endereco_entrega=endereco,
                    )

                    for item in itens:
                        produto = item["produto"]
                        quantidade = item["quantidade"]

                        atualizados = Produto.objects.filter(
                            pk=produto.pk,
                            quantidade_estoque__gte=quantidade,
                        ).update(
                            quantidade_estoque=F("quantidade_estoque") - quantidade
                        )

                        if atualizados == 0:
                            raise EstoqueInsuficiente(produto.nome)

                        produto.refresh_from_db(fields=["preco"])

                        ItemPedido.objects.create(
                            pedido=pedido,
                            produto=produto,
                            quantidade=quantidade,
                            preco_unitario=produto.preco,
                        )

            except EstoqueInsuficiente as erro:
                contexto["erro"] = f"Estoque insuficiente para {erro}."
                return render(request, "carrinho/finalizar.html", contexto)

            request.session.pop("carrinho", None)
            request.session["pedido_confirmado"] = pedido.pk
            return redirect("pedidos:carrinho")

        return render(request, "carrinho/finalizar.html", contexto)

    contexto["pedido_confirmado"] = request.session.pop("pedido_confirmado", None)
    return render(request, "carrinho/detalhe.html", contexto)

@require_POST
def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, pk=produto_id)
    carrinho = request.session.get("carrinho", {})

    chave = str(produto.pk)
    quantidade_atual = carrinho.get(chave, 0)

    if quantidade_atual < produto.quantidade_estoque:
        carrinho[chave] = quantidade_atual + 1
        request.session["carrinho"] = carrinho

    return redirect("pedidos:carrinho")

@require_POST
def atualizar_carrinho(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)

    if chave not in carrinho:
        return redirect("pedidos:carrinho")

    produto = get_object_or_404(Produto, pk=produto_id)

    try:
        quantidade = int(request.POST.get("quantidade", ""))
    except ValueError:
        return redirect("pedidos:carrinho")

    if 1 <= quantidade <= produto.quantidade_estoque:
        carrinho[chave] = quantidade
        request.session["carrinho"] = carrinho

    return redirect("pedidos:carrinho")


@require_POST
def remover_do_carrinho(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)

    carrinho.pop(chave, None)
    request.session["carrinho"] = carrinho

    return redirect("pedidos:carrinho")