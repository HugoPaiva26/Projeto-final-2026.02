
import os
import sys
import json
from pathlib import Path

# Identifica a pasta raiz do projeto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Adiciona a raiz do projeto ao caminho do Python.
sys.path.insert(0, str(BASE_DIR))

# Configura o ambiente do Django.
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

import django

django.setup()

# Importa o model após configurar o Django.
from produtos.models import Categoria
from django.db import transaction


# Caminho do arquivo externo com os dados.
ARQUIVO = BASE_DIR / "_dados_iniciais" / "categorias.json"


def inserir_categorias():

    # Contadores de categorias.
    inseridas = 0
    existentes = 0

    # Lê os dados do arquivo JSON.
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        categorias = json.load(arquivo)

    print("\nIniciando cadastro de categorias...\n")

    # Garante a integridade da operação no banco.
    with transaction.atomic():

        for dados in categorias:

            categoria, criada = Categoria.objects.get_or_create(
                nome=dados["nome"],
                defaults={
                    "descricao": dados.get("descricao")
                }
            )

            if criada:
                inseridas += 1
                print(f"[INSERIDA] {categoria.nome}")

            else:
                existentes += 1
                print(f"[JA EXISTE] {categoria.nome}")

    # Exibe o resultado final.
    print("\n" + "=" * 45)
    print("CADASTRO FINALIZADO")
    print("=" * 45)
    print(f"Categorias lidas: {len(categorias)}")
    print(f"Categorias inseridas: {inseridas}")
    print(f"Categorias ja existentes: {existentes}")
    print("=" * 45)


if __name__ == "__main__":
    inserir_categorias()
