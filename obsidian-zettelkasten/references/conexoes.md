# Como conectar uma nota

Ler só quando estiver em dúvida sobre qual Âncora ou nota linkar.

## Escolher a Âncora

1. Liste as Âncoras do seu vault (pasta indicada em `ancoras` no `memoria.md`, ou `python scripts/validar_nota.py --ancoras`).
2. Escolha pelo assunto principal da nota, não pelo detalhe. Nota sobre "preço de curso" vai em `vendas`, não em `curso`.
3. Nenhuma Âncora serve e o tema vai se repetir: proponha criar uma nova ao usuário (template `anchor` em `templates.md`).

## Sinais de nota mal conectada

- `permanent` sem seção `## Conexões`.
- Nenhuma Âncora linkada.
- Menos de 2 links de saída.
- Nenhuma outra nota aponta para ela (link de entrada).
- Pessoa ou empresa citada em texto solto, sem `[[link]]`.
- `related` com mais de um link ou sem aspas.

## Onde procurar notas para linkar

Ordem: o que a conversa já mencionou, depois a Âncora do tema (ela lista as notas), depois o índice do projeto. Só então `search_notes` ou busca no disco.
