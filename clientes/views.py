from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.db import transaction
from django.shortcuts import get_object_or_404
from .models import Cliente, EnderecoEntrega
from django import forms

from pedidos.models import Pedido
from .forms import (
    UsuarioForm, 
    ClienteForm, 
    UsuarioEdicaoForm,
    ClienteEdicaoForm,
    EnderecoEntregaForm,
    )

# Create your views here.
@login_required
def perfil(request):
    pedidos = Pedido.objects.filter(
        cliente__usuario=request.user,
    ).order_by("-criado_em")
    return render(request, "conta/perfil.html", {"pedidos": pedidos})

def registro(request):

    if request.method == "POST":

        usuario_form = UsuarioForm(request.POST)
        cliente_form = ClienteForm(request.POST)

        if usuario_form.is_valid() and cliente_form.is_valid():

            with transaction.atomic():

                usuario = usuario_form.save()

                cliente = cliente_form.save(commit=False)
                cliente.usuario = usuario
                cliente.save()

            login(request, usuario)

            return redirect("clientes:perfil")

    else:

        usuario_form = UsuarioForm()
        cliente_form = ClienteForm()

    return render(request, "clientes/registro/registro.html", {
        "usuario_form": usuario_form,
        "cliente_form": cliente_form,
    })
    
@login_required
def editar_perfil(request):

    cliente = get_object_or_404(
        Cliente,
        usuario=request.user
    )

    if request.method == "POST":

        usuario_form = UsuarioEdicaoForm(
            request.POST,
            instance=request.user
        )

        cliente_form = ClienteEdicaoForm(
            request.POST,
            request.FILES,
            instance=cliente
        )

        if usuario_form.is_valid() and cliente_form.is_valid():

            with transaction.atomic():
                usuario_form.save()
                cliente_form.save()

            return redirect("clientes:perfil")

    else:

        usuario_form = UsuarioEdicaoForm(
            instance=request.user
        )

        cliente_form = ClienteEdicaoForm(
            instance=cliente
        )

    return render(request, "conta/editar_perfil.html", {
        "usuario_form": usuario_form,
        "cliente_form": cliente_form,
    })
    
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
        
@login_required
def cadastrar_endereco(request):

    cliente = get_object_or_404(
        Cliente,
        usuario=request.user
    )

    if request.method == "POST":

        form = EnderecoEntregaForm(request.POST)

        if form.is_valid():

            endereco = form.save(commit=False)
            endereco.cliente = cliente
            endereco.save()

            return redirect("clientes:perfil")

    else:

        form = EnderecoEntregaForm()

    return render(request, "conta/cadastrar_endereco.html", {
        "form": form,
    })
    
@login_required
def editar_endereco(request, pk):

    endereco = get_object_or_404(
        EnderecoEntrega,
        pk=pk,
        cliente__usuario=request.user
    )

    if request.method == "POST":

        form = EnderecoEntregaForm(
            request.POST,
            instance=endereco
        )

        if form.is_valid():

            form.save()

            return redirect("clientes:perfil")

    else:

        form = EnderecoEntregaForm(
            instance=endereco
        )

    return render(request, "conta/editar_endereco.html", {
        "form": form,
        "endereco": endereco,
    })