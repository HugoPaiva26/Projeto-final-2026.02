import os
import sys
import json
from pathlib import Path
from decimal import Decimal

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from produtos.models import Categoria, Produto
from django.db import transaction

ARQUIVO = BASE_DIR / '_dados_iniciais' / 'produtos.json'


def inserir_produtos():
    with ARQUIVO.open('r', encoding='utf-8') as arquivo:
        produtos = json.load(arquivo)

    inseridos = existentes = 0
    categorias = {c.nome: c for c in Categoria.objects.all()}
    faltantes = sorted({p['categoria'] for p in produtos} - categorias.keys())
    if faltantes:
        raise ValueError('Categorias nao cadastradas: ' + ', '.join(faltantes))

    with transaction.atomic():
        for dados in produtos:
            if Produto.objects.filter(nome=dados['nome']).exists():
                existentes += 1
                print(f"[JA EXISTE] {dados['nome']}")
                continue

            produto = Produto(
                nome=dados['nome'],
                categoria=categorias[dados['categoria']],
                descricao=dados.get('descricao'),
                preco=Decimal(dados['preco']),
                quantidade_estoque=dados['quantidade_estoque'],
            )
            produto.full_clean()
            produto.save()
            inseridos += 1
            print(f'[INSERIDO] {produto.nome}')

    print('\nCADASTRO FINALIZADO')
    print(f'Produtos lidos: {len(produtos)}')
    print(f'Produtos inseridos: {inseridos}')
    print(f'Produtos ja existentes: {existentes}')


if __name__ == '__main__':
    inserir_produtos()
