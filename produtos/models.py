from django.db import models


class Categoria(models.Model):
    """
    Agrupa produtos por tipo de uso.

    Exemplos:
    - Nacional
    - Internacional
    - Seleção
    """

    # Nome obrigatório da categoria.
    nome = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nome",
    )

    descricao = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descrição",
    )

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Produto(models.Model):
    """
    Representa a camisa disponível para venda.
    """

    categoria = models.ForeignKey(
        to=Categoria,
        on_delete=models.CASCADE,
        related_name="produtos",
        verbose_name="Categoria",
    )

    nome = models.CharField(
        max_length=150,
        verbose_name="Nome do produto",
    )

    descricao = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descrição",
    )

    imagem = models.ImageField(
        upload_to="produtos/",
        blank=True,
        null=True,
        verbose_name="Imagem",
    )

    preco = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Preço",
    )

    quantidade_estoque = models.PositiveIntegerField(
        default=0,
        verbose_name="Quantidade em estoque",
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
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class ComentarioAvaliacao(models.Model):
    """
    Avaliação e comentário de um cliente sobre um produto.
    """

    cliente = models.ForeignKey(
        to="clientes.Cliente",
        on_delete=models.CASCADE,
        related_name="avaliacoes",
        verbose_name="Cliente",
    )

    produto = models.ForeignKey(
        to=Produto,
        on_delete=models.CASCADE,
        related_name="avaliacoes",
        verbose_name="Produto",
    )

    texto = models.TextField(
        verbose_name="Comentário",
    )

    nota = models.PositiveSmallIntegerField(
        # Valores permitidos: 1, 2, 3, 4 e 5.
        choices=[(nota, str(nota)) for nota in range(1, 6)],
        verbose_name="Nota",
    )

    criado_em = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em",
    )

    class Meta:
        verbose_name = "Comentário e avaliação"
        verbose_name_plural = "Comentários e avaliações"
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.produto.nome} - nota {self.nota}"


class Time(models.Model):

    nome = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nome do time",
    )

    class Meta:
        verbose_name = "Time"
        verbose_name_plural = "Times"
        ordering = ["nome"]

    def __str__(self):
        return self.nome