# Templates por tipo de nota

Use o template do tipo que você vai criar. Apague o que ficar sem conteúdo (bloco vazio, comentário de exemplo).

## permanent

```markdown
---
title: "[Afirmação ou pergunta que captura a ideia]"
type: permanent
date: YYYY-MM-DD
tags:
  - [tema]
status: seedling
source: ""
related: "[[Âncora ou nota principal]]"
---

# [Título]

[1 a 3 parágrafos com [[wikilinks]] inline. Mais que isso: dividir a nota.]

## Conexões
- [[Nota relacionada]]: [motivo da conexão]
```

## literature

```markdown
---
title: "Literatura: [Nome da fonte]"
type: literature
date: YYYY-MM-DD
tags:
  - literatura
  - [tema]
status: growing
source: "[Autor, obra ou URL]"
related: "[[Âncora]]"
---

# Literatura: [Nome da fonte]

## Resumo em 3 frases
[O que é. Por que importa. O que muda com isso.]

## Insights extraíveis
- **[Insight 1]** → [[Nota permanente relacionada]]
- **[Insight 2]** → a processar

## Notas a criar a partir daqui
- [ ] [[Ideia A]] (seedling)
```

## reference

Igual à `literature`, com `type: reference`, para artigo, citação, teoria ou estudo curto. Guarde em `referencia`.

## author

```markdown
---
title: "[Nome Completo]"
type: author
date: YYYY-MM-DD
tags:
  - autor
status: seedling
---

# [Nome Completo]

[Quem é, em 1 a 2 frases, e por que aparece no seu vault.]

## Aparece em
- [[Nota onde a pessoa foi citada]]
```

## fleeting

```markdown
---
title: "[Ideia em uma frase]"
type: fleeting
date: YYYY-MM-DD
tags:
  - efemera
status: seedling
---

[A ideia como veio, sem polir. Processar depois em nota permanente.]
```

## meeting

```markdown
---
title: "Reunião: [contexto] YYYY-MM-DD"
type: meeting
date: YYYY-MM-DD
tags:
  - reuniao
status: growing
---

## Decisões tomadas
-

## Tarefas geradas
- [ ] [Tarefa] (responsável: [pessoa])

## Insights para o vault
→ [[Nota a criar]]
```

## anchor (Âncora)

```markdown
---
title: "[Tema]"
type: anchor
date: YYYY-MM-DD
tags:
  - ancora
---

# [Tema]

[Uma frase sobre o que este tema reúne.]

## Notas
- [[Nota 1]]
```
