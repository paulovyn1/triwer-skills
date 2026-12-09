# Memória e onboarding rápido

Lido no BOOT (passo 1). Serve para a skill não perguntar duas vezes a mesma
coisa e para o aluno poder parar e voltar de onde parou.

O arquivo vive em `~/.claude/skills/rastreio-meta-triwer/memoria.md`. Os
instaladores nunca sobrescrevem esse arquivo.

**Nunca grave nesse arquivo:** token da API de Conversões, senha, código de
verificação ou dado de cartão. Só IDs públicos (pixel, GA4, GTM) e estado.

## Onboarding rápido (só se `memoria.md` não existe)

Pergunte **numa mensagem só**, pulando o que o aluno já disse ou que existe em
`~/.claude/skills/onboarding-triwer/memoria.md`:

1. Endereço do site e onde ele foi feito (WordPress, página estática, outro).
2. Onde fica o domínio (Registro.br, Cloudflare, GoDaddy, Hostinger, cPanel).
3. Modo escolhido (1: Claude assume o navegador, 2: guiado).
4. O que já existe de rastreamento (Pixel, GTM, GA4, Stape, plugin de pixel).

## Formato do `memoria.md`

```markdown
# Memória, Rastreio Meta Triwer
_Última atualização: [data]_

## Perfil
- Site: [url] | Plataforma: [WordPress | estática | outra]
- Domínio gerenciado em: [provedor]
- Modo: [1 | 2]

## IDs (públicos, sem token)
- Pixel da Meta: [id]
- GA4: [G-XXXXXXX] (propriedade em [conta Google])
- GTM web: [GTM-XXXXXXX] (conta Google: [e-mail])
- GTM servidor: [GTM-XXXXXXX]
- Stape: contêiner [nome] | domínio [stape.seudominio.com.br]

## Linha de base (data: [..])
- PageView: navegador [n], servidor [n], cobertura [%], desduplicação [ok | alerta], nota [x/10]
- Iniciar finalização: [n] eventos, nota [x] | Compra: [n] eventos

## Etapas
- [ ] Meta: token gerado, código de teste anotado, lista de permissão, eventos automáticos desligados
- [ ] Stape: contêiner, subdomínio com HTTPS, URL no GTM servidor
- [ ] GTM web: variáveis, tag Google, page_view, Pixel
- [ ] GTM servidor: API de Conversões (com teste), GA4, publicado
- [ ] Site: GTM instalado, pixels antigos desligados, cache limpo
- [ ] Teste: mesmo ID de evento no navegador e no servidor, GA4 em tempo real
- [ ] Código de teste removido e versão republicada
- [ ] Conferência de 48 horas feita

## Preferências aprendidas
- [data] [o que o aluno corrigiu e vale para as próximas vezes]

## Pendências
- [..]
```
