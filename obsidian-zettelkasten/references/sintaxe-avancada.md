# Sintaxe avançada do Obsidian

Ler só quando a nota pedir destaque, link para seção, embed ou highlight. Usar quando agrega, não por padrão.

## Callouts

Para a ideia central, avisos ou exemplos. Máximo 1 a 2 por nota. Callout é destaque, não substitui parágrafo.

```markdown
> [!idea] Ideia central
> A frase mais importante da nota em uma linha.

> [!example] Exemplo
> Caso concreto que ilustra o conceito.

> [!warning] Atenção
> Exceção ou armadilha comum.
```
Tipos: `idea`, `example`, `warning`, `tip`, `quote`, `info`.

## Anchors em wikilinks

Linkam direto numa seção de nota longa. Em nota curta, o link da nota inteira basta.

```markdown
[[Nome da Nota Longa#Título da seção]]
```

## Embeds

Carregam a nota inteira dentro da hospedeira. Preferir wikilink simples.

```markdown
![[Nome da Nota]]
![[imagem.png|400]]
```

## Highlights inline

Só no conceito mais central da nota.

```markdown
Quem fica perto de você é quem ==agrega valor==, não quem só conhece.
```
