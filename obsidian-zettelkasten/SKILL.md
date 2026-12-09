---
name: obsidian-zettelkasten
description: >
  Comportamento padrão para TODA escrita, criação ou atualização de notas no Obsidian do
  aluno, no método Zettelkasten: frontmatter correto, tipo e pasta certos, wikilinks inline,
  Âncora e conexões, sem nota duplicada nem link quebrado. Acionar SEMPRE que o aluno pedir
  "salva no Obsidian", "cria uma nota", "adiciona ao meu vault", "registra no Obsidian",
  "documenta no Obsidian", "atualiza no Obsidian", ou quando qualquer ferramenta ou skill
  for gravar conteúdo no vault dele. No primeiro uso, descobre sozinha onde fica o vault do
  aluno e guarda o caminho. NÃO acionar para: processar uma leitura inteira com sessão
  socrática (leitura-ativa), gravar no Acervo do Notion (notion-zettelkasten-si).
metadata: "v3.0.0 — dezembro 2026 — reescrita da v2.0.0: descobre o vault no primeiro uso (memoria.md), valida a nota em disco (scripts/validar_nota.py) e lê as Âncoras direto da pasta (a v2 guardava uma lista que ficava velha), funciona sem o conector MCP do Obsidian e checa versão no início."
---

# Obsidian Zettelkasten

Toda nota é um nó numa rede. Nota criada sem conexão vira lixo. Esta skill grava notas no vault do aluno do jeito certo, toda vez.

`S` = pasta desta skill (`~/.claude/skills/obsidian-zettelkasten`). No Windows, `~` é `%USERPROFILE%`.

## BOOT: executar sempre ao iniciar

### Verificação de versão

Leia o arquivo `VERSION` (ao lado deste `SKILL.md`). Tente buscar `https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/obsidian-zettelkasten/CHANGELOG.md` com a ferramenta de acesso à web do ambiente (`WebFetch` no Claude Code e Desktop). Se não conseguir acessar, não diga nada e siga.

Compare a primeira entrada do CHANGELOG remoto com a versão local:
- **Igual:** siga sem dizer nada.
- **Remota mais nova, sem `[CRITICAL]`:** avise em uma linha ("Há uma versão nova da obsidian-zettelkasten, v[local] para v[remota]. Atualize quando puder.") e siga.
- **Remota mais nova, com `[CRITICAL]`:** pare. Explique em 2 a 3 linhas o motivo, com base na entrada, e mande atualizar: Windows `irm https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/scripts/instalar-obsidian-zettelkasten-windows.ps1 | iex`, Mac ou Linux `curl -fsSL https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/scripts/instalar-obsidian-zettelkasten-mac.sh | bash`. No claude.ai, baixar o `.zip` novo e reenviar em Settings, Capabilities, Skills. Espere o aluno confirmar.

### Passo 0: achar o vault (só na primeira vez)

Leia `S/memoria.md`. Se ele existir e tiver as linhas `vault:` e `ancoras:`, confirme que a pasta do vault ainda existe e **pule este passo**. Se a pasta sumiu, refaça só o que mudou.

Sem `memoria.md` válido (não existe, ou existe sem as linhas `vault:` e `ancoras:`):

- **`memoria.md` da v2.0.0** (tem estrutura, produtos e convenções do aluno): **não apague nada**. Reaproveite os nomes de pastas que já estão lá, acrescente só as linhas novas no fim e ignore qualquer lista de Âncoras antiga (a lista real vem da pasta).

1. Rode `python "S/scripts/achar_vault.py"` (Mac e Linux: `python3`). Ele lista os vaults que o Obsidian conhece neste computador, o mais recente primeiro.
2. Mostre ao aluno e confirme qual é o vault onde as notas vão morar. Se houver só um, pergunte "é este?". Se não achar nenhum ou Python não existir, peça o caminho da pasta do vault (no Obsidian: clicar no nome do vault, depois em "Mostrar no explorador").
3. Liste as pastas da raiz do vault e descubra onde ficam as Âncoras, as Permanentes, a Literatura, a Referência, as Efêmeras, os Autores e as Estratégias. Aceite o nome que o aluno já usa (ex.: "MOCs" para Âncoras).
4. O que não existir, proponha criar com estes nomes e **espere o ok antes de criar**:

   ```
   01. ⚓ Âncoras/
   04. 🧩 Recursos/Notas/
     1. Efêmeras/  2. Referência/  3. Literatura/  4. Permanentes/
     6. Estratégias/  7. Autores/
   ```
   Se o aluno preferir outros nomes, use os dele.
5. Grave `S/memoria.md` (caminhos relativos à raiz do vault, exceto `vault`):

   ```
   vault: C:\caminho\do\vault
   ancoras: 01. ⚓ Âncoras
   efemeras: 04. 🧩 Recursos/Notas/1. Efêmeras
   referencia: 04. 🧩 Recursos/Notas/2. Referência
   literatura: 04. 🧩 Recursos/Notas/3. Literatura
   permanentes: 04. 🧩 Recursos/Notas/4. Permanentes
   estrategias: 04. 🧩 Recursos/Notas/6. Estratégias
   autores: 04. 🧩 Recursos/Notas/7. Autores
   ```
   `memoria.md` é do aluno: nunca sobrescreva em atualização e nunca envie para lugar nenhum.

## Como gravar

- **Direto em disco** (Read, Write, Edit no caminho do `vault`) é o padrão. Funciona com ou sem conector do Obsidian.
- Se o aluno tiver o conector MCP do Obsidian, confirme que ele aponta para o mesmo vault de `memoria.md` antes de usar.
- `create_or_update_note` e `Write` **sobrescrevem a nota inteira**. Ao atualizar nota existente, leia primeiro e mande tudo, com frontmatter. Para acrescentar, use `append_to_note` ou Edit.
- "Reescrever" uma nota = criar nova nota com sufixo de versão (`v2`). Nunca sobrescrever a original.
- Nota substituída: linkar à versão vigente e marcar como substituída, sem copiar o conteúdo.

## Passo 1: tipo e pasta

| Tipo | Quando | Pasta (chave do `memoria.md`) |
|---|---|---|
| `fleeting` | captura bruta, ideia não processada | `efemeras` |
| `literature` | síntese de fonte externa (livro, curso, vídeo) | `literatura` |
| `permanent` | insight próprio, ideia atômica | `permanentes` |
| `reference` | artigo, citação, teoria, estudo | `referencia` |
| `author` | **qualquer pessoa** citada pela primeira vez | `autores` |
| `strategy` | estratégia concreta aplicável | `estrategias` |
| `project` / `index` | nota de projeto, nota mãe de projeto | pasta de projetos do aluno |
| `anchor` | tema que reúne notas | `ancoras` |

- `permanent` guarda UMA ideia. Duas ou mais: dividir.
- Pessoa citada pela primeira vez vira nota `author` (`[Nome Completo].md`), linkada de ida e volta. Nunca `permanent` ou `reference` para pessoas.
- Projeto com 3 ou mais satélites previstas: criar o índice antes. Ler `S/references/indices.md`.
- Templates de cada tipo: `S/references/templates.md`.

## Passo 2: frontmatter

Violação quebra as propriedades do Obsidian:
1. `tags` sempre em lista com traços, nunca inline `[a, b]`.
2. `date` e `type` sempre preenchidos.
3. `related` aceita no máximo 1 wikilink, entre aspas duplas incluindo os colchetes: `related: "[[Nome Exato]]"`. Sem aspas o Obsidian mostra erro vermelho. Várias conexões vão só em `## Conexões` no corpo.
4. Corrigir `related` pelo dropdown do Obsidian pode apagar caracteres do título e criar arquivo duplicado. Depois de correção feita fora desta skill, releia o arquivo inteiro.
5. Notas antigas do aluno podem usar `Data:` e `Tipo:` em maiúsculo. Não altere, só acrescente.

```yaml
---
title: "Título como afirmação ou pergunta, nunca só substantivo"
type: permanent
date: YYYY-MM-DD
tags:
  - tema
aliases:
  - "Nome alternativo ou sigla"
status: seedling
source: ""
related: "[[Nome Exato da Nota]]"
---
```

`aliases` só quando há variação real. `status`: `seedling` bruta, `growing` em desenvolvimento, `evergreen` madura.

**Proveniência** (decide `type`, `source` e `status`):
- Ideia ou conclusão do próprio aluno: `type: permanent`, `source: ""`.
- Fonte externa (livro, curso, vídeo, outra pessoa): `type: literature`, `source` com autor e obra. Não trate como ideia do aluno.
- Inferência sua que o aluno não confirmou: `status: seedling`, marcada como hipótese no corpo.

## Passo 3: estrutura interna

**Toda entidade nomeada no corpo vira `[[wikilink]]` inline:** pessoas, empresas, produtos, conceitos com nota própria, outras notas do vault. Ruim: "Ana falou sobre networking". Certo: "[[Ana Souza]] falou sobre [[networking]]". Link de saída vive no corpo, não só em `## Conexões`. Se a nota do link não existe, crie como satélite `seedling`. Sem link quebrado.

**Conceito abstrato** (para não linkar toda palavra-chave):
- Conversa longa: vira link o termo que o aluno usou como substantivo isolado, não o que só apareceu no seu resumo.
- Texto colado para registrar: os 2 a 3 substantivos mais centrais do **texto-fonte**. Veja se a nota existe (busca pelo nome do arquivo). Existe: linke. Não existe e é central: satélite `seedling`.
- Frase de transição ("nível de consciência") não é conceito.

**`permanent` e `strategy`:**
```markdown
# [Título]

[1 a 3 parágrafos com [[wikilinks]] inline. Mais que isso: dividir a nota.]

## Conexões
- [[Nota A]]: [motivo]
- [[Nota B]]: [motivo]
```

Sintaxe de callout, anchor, embed e highlight: `S/references/sintaxe-avancada.md`, só se a nota pedir.

## Passo 4: conexões

Mínimo para `permanent`: 2 links de saída, 1 Âncora, 1 link de entrada.

- **Saída e duplicata:** use primeiro o que a conversa já mencionou. Antes de criar, abra a Âncora ou o índice do tema e veja se já existe nota próxima. Existe: atualize em vez de criar. Busca solta no vault só se o tema não tem Âncora nem índice.
- **Âncora:** ler os nomes na pasta `ancoras` do `memoria.md` (ou `python S/scripts/validar_nota.py --ancoras`) e escolher pelo assunto. A lista vive na pasta, então Âncora nova já vale. Dúvida: `S/references/conexoes.md`.
- **Entrada:** linkar a nova nota de 1 a 2 notas existentes (Âncora do tema primeiro). Se a Âncora não lista notas no corpo, acrescente a nova nela.
- **Satélites:** conceito que merece nota e não existe: criar `seedling` e linkar de volta.

## Passo 5: validar e relatar

Antes de dar a nota como pronta:

```
python "S/scripts/validar_nota.py" "<caminho da nota>"
```

Ele confere frontmatter, `related`, wikilinks sem nota, Âncora, 2 links de saída, `## Conexões` e link de entrada. Corrija todo ERRO. Sem Python no computador, faça essa conferência à mão com a lista dos Passos 2 e 4.

Relatório final:
```
✅ [[Nome da Nota]] · type: permanent · status: seedling
📎 Saída: [[Nota A]], [[Nota B]]
🔗 Entrada adicionada em: [[Âncora X]], [[Nota Y]]
⚠️ Pendências: [se houver]
```

## Regras invioláveis

1. Nunca criar nota sem frontmatter.
2. Nunca criar `permanent` sem Âncora linkada.
3. Nunca duplicar: tema que já tem nota, atualizar.
4. Nunca título genérico: afirmação ou pergunta.
5. Nunca ler o vault inteiro para achar algo: Âncora, índice, depois busca pontual.
6. Projeto com índice: ler o índice e só a satélite relevante.
7. Nunca dar a nota como pronta sem validar.
8. Nunca gravar nada fora da pasta `vault` do `memoria.md`.

## Referências (abrir só quando a condição ocorrer)

- `S/references/templates.md`: template do tipo a criar.
- `S/references/conexoes.md`: dúvida sobre Âncora ou conexão.
- `S/references/indices.md`: criar ou atualizar nota índice.
- `S/references/sintaxe-avancada.md`: callout, anchor, embed, highlight.
- `S/scripts/achar_vault.py`, `S/scripts/validar_nota.py`: descoberta do vault e validação.
