from decimal import Decimal
from django.db import models


class Pedido(models.Model):

    class Status(models.TextChoices):

        PENDENTE = "pendente", "Pendente"
        PAGO = "pago", "Pago"
        ENVIADO = "enviado", "Enviado"
        ENTREGUE = "entregue", "Entregue"
        CANCELADO = "cancelado", "Cancelado"

    cliente = models.ForeignKey(
        to="clientes.Cliente",
        on_delete=models.CASCADE,
        related_name="pedidos",
        verbose_name="Cliente",
    )

    endereco_entrega = models.ForeignKey(
        to="clientes.EnderecoEntrega",
        on_delete=models.PROTECT,
        related_name="pedidos",
        verbose_name="Endereço de entrega",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDENTE,
        verbose_name="Status",
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em",
    )

    atualizado_em = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado em",
    )

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ["-criado_em"]

    def __str__(self):
        return f"Pedido #{self.pk} - {self.cliente}"

    def total_pedido(self):

        total = Decimal("0.00")

        for item in self.itens.all():
            total += item.quantidade * item.preco_unitario

        return total


class ItemPedido(models.Model):

    pedido = models.ForeignKey(
        to=Pedido,
        on_delete=models.CASCADE,
        related_name="itens",
        verbose_name="Pedido",
    )

    produto = models.ForeignKey(
        to="produtos.Produto",
        on_delete=models.PROTECT,
        related_name="itens_pedido",
        verbose_name="Produto",
    )

    quantidade = models.PositiveIntegerField(
        default=1,
        verbose_name="Quantidade",
    )

    preco_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Preço unitário",
    )

    class Meta:
        verbose_name = "Item do pedido"
        verbose_name_plural = "Itens do pedido"
        ordering = ["pedido", "produto"]

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"

    def subtotal(self):
        return self.quantidade * self.preco_unitario