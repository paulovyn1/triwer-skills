# Comandos do notion.py

`S` = pasta da skill `notion-zettelkasten-si`. Rode `python "S/scripts/notion.py" <comando>` (Mac/Linux: `python3`). Token na variável `NOTION_API_TOKEN`. Sem ele, veja `conectar-api-notion.md`.

| Preciso de | Comando |
|---|---|
| Conferir token e conexão | `teste` |
| Achar página ou banco pelo nome | `buscar "termo" [--tipo page\|database] [--max 20]` |
| Ler uma página | `ler <id\|url> [--profundo] [--stdout]` |
| Ver colunas e opções de um banco | `schema <id_banco>` |
| Listar linhas de um banco | `base <id_banco> [--filtro texto] [--max 200]` |
| Mandar uma página para a lixeira | `arquivar <id\|url>` |

- `ler` e `base` gravam um `.md` na pasta `NOTION_SAIDA` (padrão: `./notion-saida`) e imprimem só o caminho e a contagem. `ler --profundo` desce nas subpáginas. `--stdout` imprime na tela e só serve para página curta.
- **Nunca abra o `.md` inteiro na conversa.** Abra só o trecho que a tarefa precisa (Grep, ou Read com limite de linhas). É nisso que está a economia.
- `base` mostra relations como ids. Para saber o nome de uma Âncora, filtre pelo banco de Âncoras, não leia página por página.
- `object_not_found` = a integração não está conectada àquela página (`···` → Conexões).
- Cerca de 3 requisições por segundo é o limite da API. O script já espera sozinho.
- O script **não cria nem edita** páginas. Isso continua pelo MCP (ver SKILL.md).
