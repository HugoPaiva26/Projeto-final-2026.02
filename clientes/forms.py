from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Cliente, EnderecoEntrega


class UsuarioForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Nome",
    )

    last_name = forms.CharField(
        max_length=150,
        required=True,
        label="Sobrenome",
    )

    email = forms.EmailField(
        required=True,
        label="E-mail",
    )

    class Meta:
        model = User

        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "password1",
            "password2",
        ]


class ClienteForm(forms.ModelForm):

    nome_social = forms.CharField(
        max_length=150,
        required=False,
        label="Nome social (opcional)",
    )

    class Meta:
        model = Cliente

        fields = [
            "cpf",
            "telefone",
            "data_nascimento",
            "sexo",
            "nome_social",
            "time_de_coracao",
        ]

        widgets = {
            "data_nascimento": forms.DateInput(
                attrs={"type": "date"}
            ),
        }

        labels = {
            "telefone": "Telefone (opcional)",
            "data_nascimento": "Data de nascimento (opcional)",
            "time_de_coracao": "Time do coração (opcional)",
        }
        
class UsuarioEdicaoForm(forms.ModelForm):
    
        class Meta:
            model = User

            fields = [
                "first_name",
                "last_name",
                "email",
            ]

            labels = {
                "first_name": "Nome",
                "last_name": "Sobrenome",
                "email": "E-mail",
            }

class ClienteEdicaoForm(forms.ModelForm):

    class Meta:
        model = Cliente

        fields = [
            "foto",
            "telefone",
            "data_nascimento",
            "sexo",
            "nome_social",
            "time_de_coracao",
        ]

        widgets = {
            "data_nascimento": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"},
            ),
            "foto": forms.ClearableFileInput(
                attrs={"accept": "image/*"}
            )
            
        }

        labels = {
            "nome_social": "Nome social (opcional)",
        }
        
class EnderecoEntregaForm(forms.ModelForm):

    class Meta:
        model = EnderecoEntrega

        fields = [
            "cep",
            "logradouro",
            "numero",
            "complemento",
            "bairro",
            "cidade",
            "estado",
        ]

        labels = {
            "cep": "CEP",
            "logradouro": "Rua ou avenida",
            "numero": "Número",
            "complemento": "Complemento (opcional)",
            "bairro": "Bairro",
            "cidade": "Cidade",
            "estado": "UF",
        }