# Onze em Campo

## Abrir a prévia

Extraia o ZIP e abra `previa-onze-em-campo.html` no Chrome ou Edge. Você pode navegar entre início, catálogo, detalhes da camisa, perfil e carrinho. No fim da página estão os links para as telas de administração e login.

Os dados são fictícios. O carrinho da prévia começa com uma camisa e guarda as alterações no navegador quando o armazenamento local está disponível. Os formulários de gestão e o login da prévia simulam a navegação.

## Usar os templates no projeto Django

A barra de navegação, o rodapé e os estilos são compartilhados. Os caminhos abaixo partem da pasta do `manage.py`. Se já houver arquivos com os mesmos nomes, compare antes de mesclar.

1. Copie a pasta `templates` e a pasta `static` para perto do `manage.py`.
2. Abra `config/settings.py`. Na configuração `TEMPLATES`, inclua `BASE_DIR / "templates"` na lista `DIRS`. Adicione `BASE_DIR / "static"` a `STATICFILES_DIRS`. Mantenha as configurações e diretórios do seu projeto que já estiverem nessas listas.
3. Faça as views renderizarem os templates correspondentes. A página inicial usa `paginas/index.html` com a lista opcional `destaques`. A listagem do catálogo usa `produtos/lista_produtos.html` e recebe a variável `produtos`. Os detalhes usam `produtos/produto_detail.html` e recebem `produto`. Para manter a estrutura do professor, use suas rotas nomeadas nos namespaces `paginas`, `produtos` e `useradmin`. A tela de login usa a view e as rotas `login` e `logout` do Django.
4. Crie as rotas do perfil e do carrinho quando for conectar essas telas. A aparência e os templates já estão no pacote. As views, a persistência do carrinho e a finalização da compra precisam ser implementadas no seu projeto.

### Páginas novas

| Template | Rota nomeada | Dados esperados |
| --- | --- | --- |
| `conta/perfil.html` | `conta:perfil` | Usuário autenticado (`user`) e seus `pedidos`. Filtre os pedidos na view pelo usuário logado. |
| `carrinho/detalhe.html` | `carrinho:detalhe` | `itens` com `produto`, `quantidade` e `subtotal` por item, além do `subtotal` do carrinho. Passe `quantidade_carrinho` nas páginas que exibem o contador. |

Os botões do carrinho aparecem quando as rotas correspondentes existem. Os nomes usados são `carrinho:adicionar`, `carrinho:atualizar`, `carrinho:remover` (cada um recebe o identificador do produto) e `carrinho:finalizar`. As ações enviam formulários POST. As telas administrativas usam os contextos e rotas do projeto do professor e dependem das permissões e verificações de acesso das views.

Os templates incluem os arquivos da referência, com `partials/_navbar-original.html` como atalho para o menu estilizado. `produtos/_card_produto.html` é um componente compartilhado entre a página inicial e o catálogo. O CSS e a imagem de capa ficam em `static/loja`. As ilustrações das camisas de exemplo são genéricas.
