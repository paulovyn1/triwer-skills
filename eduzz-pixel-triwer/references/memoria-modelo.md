# Memória e onboarding rápido

Lido no BOOT (passo 1). Serve para a skill não perguntar duas vezes a mesma
coisa e para o aluno poder parar e voltar de onde parou.

O arquivo vive em `~/.claude/skills/eduzz-pixel-triwer/memoria.md`. Os
instaladores nunca sobrescrevem esse arquivo.

**Nunca grave nesse arquivo:** token da API de Conversões, senha ou código de
verificação. Só IDs públicos e estado.

## Onboarding rápido (só se `memoria.md` não existe)

Pergunte **numa mensagem só**, pulando o que existir em
`~/.claude/skills/rastreio-meta-triwer/memoria.md` ou que o aluno já disse:

1. ID do pixel da Meta e ID do GA4 (`G-XXXXXXX`).
2. Quais produtos da Eduzz vendem hoje e qual está em anúncio.
3. Modo escolhido (1: Claude assume o navegador, 2: guiado).
4. Se roda campanha no Google Ads ou TikTok (define o que manter na Eduzz).

## Formato do `memoria.md`

```markdown
# Memória, Eduzz Pixel Triwer
_Última atualização: [data]_

## IDs (públicos, sem token)
- Pixel da Meta: [id] | GA4: [G-XXXXXXX]
- Domínio do checkout na lista de permissão da Meta: [sim | não verificado]
- Roda Google Ads: [sim | não] | TikTok: [sim | não]
- Modo: [1 | 2]

## Produtos
| Produto | Link do checkout | Integrações antes | Facebook | GA4 | UA | GTM | AdWords | Teste do checkout | Compra real |
|---|---|---|---|---|---|---|---|---|---|
| [nome] | [url] | [GTM-..., UA-...] | [ok] | [ok] | [removido] | [removido] | [removido] | [data, ok] | [pendente] |

## Linha de base (data: [..])
- Iniciar finalização: [n] eventos, nota [x] | Compra: [n] eventos

## Pendências
- [ex.: perguntar ao suporte da Eduzz sobre o IP; avisar na primeira venda]

## Preferências aprendidas
- [data] [o que o aluno corrigiu e vale para as próximas vezes]
```
