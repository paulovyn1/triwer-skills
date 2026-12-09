# Notas Índice: quando criar e como estruturar

Ler este arquivo só quando for criar ou atualizar uma nota `index` ou um projeto com satélites.

## Quando criar

Projeto ou banco com **3 ou mais notas satélite** previstas, ou que cresce ao longo do tempo (planejamento de um lançamento, banco de histórias, série de aulas). Crie o índice **antes** das satélites. Motivo: economia de tokens. O Claude lê só o índice e abre a satélite que a tarefa pede.

## Frontmatter do índice

```yaml
---
title: "[Nome do Projeto]: Index"
type: index
date: YYYY-MM-DD
tags:
  - tema
status: seedling
---
```

## Corpo: dois padrões

**Padrão A: projeto com etapas sequenciais.** Blocos, nesta ordem:

1. Protocolo Claude:
```markdown
> **Protocolo Claude, como continuar em nova sessão:**
> 1. Leia este índice primeiro.
> 2. Leia a última nota satélite com status `✅ concluída`.
> 3. Continue pela primeira etapa com status `⬜ pendente`.
> 4. Ao concluir uma etapa, atualize o status neste índice.
> 5. Objetivo final: [entregável].
```
2. Tabela de status: etapa, status (`⬜ pendente` ou `✅ concluída`) e link da satélite.
3. Instruções por etapa: o que coletar, produzir e entregar.
4. Frontmatter padrão das satélites.

**Padrão B: banco ou acervo que cresce.** Blocos, nesta ordem:

1. Protocolo Claude:
```markdown
> Leia **este** arquivo (não o banco inteiro) para checar duplicata antes de adicionar.
> Depois use `append_to_note` ou edite o banco correspondente. Atualize o contador.
```
2. Sumário do conteúdo atual por seção: contagem e lista do que existe.
3. Instruções de atualização: tabela ação e procedimento.

## Frontmatter das satélites

```yaml
---
title: "[Nome da Etapa]"
type: project
date: YYYY-MM-DD
tags:
  - tema
status: seedling
---
```

## Regra de leitura com índice

1. Ler só o índice primeiro.
2. Identificar a satélite relevante e ler só ela.
3. Nunca ler todas as satélites de uma vez.
4. Ao concluir uma satélite, atualizar o status no índice na hora.
