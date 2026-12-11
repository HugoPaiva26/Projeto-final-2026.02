
from django.contrib.auth.models import User
from django.db import models
# Create your models here.

class Cliente(models.Model):
    """
    Perfil estendido do usuário padrão do Django.

    Cada Cliente está ligado a apenas um User.
    """

    class Sexo(models.TextChoices):
        """
        Opções inclusivas para o campo sexo.
        """

        FEMININO = "F", "Feminino"
        MASCULINO = "M", "Masculino"
        NAO_INFORMADO = "N", "Prefiro não informar"
        OUTRO = "O", "Outro"

    # OneToOneField cria uma relação um-para-um.
    # Um User pode ter apenas um Cliente.
    # CASCADE: se o User for excluído, o Cliente também será.
    usuario = models.OneToOneField(
        to=User,
        on_delete=models.CASCADE,
        related_name="cliente",
        verbose_name="Usuário",
    )

    telefone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name="Telefone",
    )

    # ImageField exige a biblioteca Pillow.
    # pip install pillow
    foto = models.ImageField(
        upload_to="clientes/fotos/",
        blank=True,
        null=True,
        verbose_name="Foto de perfil",
    )  

    sexo = models.CharField(
        max_length=1,
        choices=Sexo.choices,
        default=Sexo.NAO_INFORMADO,
        verbose_name="Sexo",
    )

    nome_social = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        verbose_name="Nome social",
    )

    data_nascimento = models.DateField(
        blank=True,
        null=True,
        verbose_name="Data de nascimento",
    )

    cpf = models.CharField(
        max_length=14,
        unique=True,
        verbose_name="CPF",
    )
    
    time_de_coracao = models.ForeignKey(
    to="produtos.Time",
    on_delete=models.SET_NULL,
    blank=True,
    null=True,
    related_name="torcedores",
    verbose_name="Time do coração",
)

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

    def __str__(self):
        return self.usuario.get_full_name() or self.usuario.username
    
class EnderecoEntrega(models.Model):
    """
    Endereço utilizado para entrega de pedidos.

    Um cliente pode ter vários endereços.
    """

    cliente = models.ForeignKey(
        to="clientes.Cliente",
        on_delete=models.CASCADE,
        related_name="enderecos_entrega",
        verbose_name="Cliente",
    )

    logradouro = models.CharField(
        max_length=200,
        verbose_name="Logradouro",
    )

    numero = models.CharField(
        max_length=20,
        verbose_name="Número",
    )

    complemento = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Complemento",
    )

    bairro = models.CharField(
        max_length=100,
        verbose_name="Bairro",
    )

    cidade = models.CharField(
        max_length=100,
        verbose_name="Cidade",
    )

    estado = models.CharField(
        max_length=2,
        verbose_name="Estado",
    )

    cep = models.CharField(
        max_length=9,
        verbose_name="CEP",
    )

    class Meta:
        verbose_name = "Endereço de entrega"
        verbose_name_plural = "Endereços de entrega"
        ordering = ["cliente", "cidade"]

    def __str__(self):
        return f"{self.logradouro}, {self.numero} - {self.cidade}/{self.estado}"