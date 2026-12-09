---
name: eduzz-pixel-triwer
description: >
  Configura o Pixel da Meta (com API de Conversões e token) e o Google Analytics 4
  em cada produto da Eduzz, tira o que duplica (Universal Analytics, Google Tag
  Manager e Google Ads sem uso) e confere no checkout real, nos Eventos de teste
  da Meta e no GA4, para Iniciar finalização da compra e Compra chegarem uma vez
  só. Trabalha em dois modos à escolha do aluno: Modo 1, o Claude assume o
  navegador e faz o passo a passo em cada produto (recomendado); Modo 2, o Claude
  guia o aluno clique a clique. Use quando o aluno ou cliente pedir "pixel na
  Eduzz", "configurar a Eduzz", "pixel de rastreamento da Eduzz", "API de
  conversões na Eduzz", "GA4 na Eduzz", "Iniciar finalização não aparece", "a
  Compra não chega na Meta", "o evento de compra está duplicado", "tirar o
  Universal Analytics da Eduzz" ou "conferir o checkout". NÃO usar para
  configurar o pixel do site ou da página de vendas (use rastreio-meta-triwer),
  nem para criar campanhas ou anúncios.
compatibility: >
  Modo 1 precisa do Claude Code, Claude Desktop ou claude.ai com a extensão
  Claude in Chrome instalada e conectada, e do aluno logado na Eduzz. Modo 2
  funciona em qualquer ambiente.
metadata: "v1.0.0, novembro 2026. Histórico em CHANGELOG.md."
---

# Eduzz Pixel Triwer

Na Eduzz, a venda acontece no checkout dela, não no site do aluno. Quem avisa a
Meta de que a pessoa abriu o checkout (Iniciar finalização da compra) e de que
comprou (Compra) é a própria Eduzz, pela integração de **Pixel de Rastreamento**
de cada produto. Se essa integração estiver incompleta, duplicada ou no produto
errado, a Meta otimiza o anúncio sem enxergar as vendas.

O que medimos no checkout da Triwer e esta skill reproduz:

- A Eduzz manda **Iniciar finalização da compra** e **PageView** para o Pixel
  assim que o checkout abre, pelo servidor dela (a extensão do Pixel no
  navegador não vê esses eventos, e isso é normal).
- A **Compra** sai da Eduzz quando o pagamento é confirmado.
- O GA4 da Eduzz manda o `page_view` do checkout e o evento de compra com valor.
- O Google Tag Manager, o Universal Analytics e o Google Ads da Eduzz, quando
  sobram, só duplicam dado ou pesam o checkout.

O aluno quase sempre é leigo. Explique cada coisa em uma frase simples antes de
pedir ou fazer. Idioma: português brasileiro.

---

## BOOT, executar sempre ao iniciar

0. **Verificação de versão:** leia o arquivo `VERSION` desta skill. Tente buscar `https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/eduzz-pixel-triwer/CHANGELOG.md` com a ferramenta de acesso à web. Se não conseguir, não mencione nada e siga. Se a entrada mais recente do CHANGELOG remoto for igual à local, siga sem dizer nada. **Só se a remota for mais nova:** leia e siga `references/atualizacao-versao.md`.
1. **Memória:** leia `~/.claude/skills/eduzz-pixel-triwer/memoria.md`, se existir (produtos, estado de cada um, IDs). Se não existir, rode o onboarding de `references/memoria-modelo.md`.
2. **IDs já levantados:** leia `~/.claude/skills/rastreio-meta-triwer/memoria.md`, se existir. Dali saem o ID do pixel e o ID do GA4. Não pergunte de novo.

---

## Regras que valem nos dois modos

1. **Quem edita é o aluno ou o Claude com a aprovação do aluno, produto por produto.** Diga o que vai mudar no produto antes de salvar.
2. **Senha, token e CAPTCHA são do aluno.** Você nunca digita nem lê o token da API de Conversões. O aluno copia na Meta e cola no campo da Eduzz. Depois você só confere que o campo foi preenchido.
3. **Confira sempre no checkout real**, no link que o cliente usa, depois de salvar. O erro mais comum é salvar no produto errado: a tela mostra tudo certo e o checkout não muda.
4. **Um caminho por ferramenta.** Pixel da Meta uma vez, GA4 uma vez. Nada de GTM por cima, nada de Universal Analytics.
5. **Compra não se testa pagando.** Nunca faça pagamento nem preencha CPF ou cartão. Para a Compra, combine com o aluno de avisar na primeira venda real e conferir na Meta e no GA4.
6. Registre em `memoria.md` cada produto concluído.

---

## Fase 0. Modo e pré-requisitos

Ofereça os dois modos (explique em uma frase cada) e recomende o Modo 1:

- **Modo 1, eu assumo o navegador (recomendado).** Eu abro a Eduzz, entro em cada produto, configuro e confiro no checkout. Você entra na conta, cola o token e aprova cada produto.
- **Modo 2, eu guio você.** Você faz cada clique e eu digo onde clicar e o que deve aparecer.

Regras de operação do modo escolhido: `references/modo-eduzz.md`.

Pré-requisitos (se faltar algo, resolva antes, não improvise):

1. **ID do pixel da Meta** (número de 15 ou 16 dígitos do Gerenciador de Eventos).
2. **Token da API de Conversões** (o aluno gera na Meta: Gerenciador de Eventos, o pixel, Configurações, API de Conversões, Gerar token de acesso). Ele guarda e cola na Eduzz, nunca no chat.
3. **ID de métrica do GA4** (`G-XXXXXXX`, em Administrador, Fluxos de dados). Se o aluno não tem GA4, ele cria a propriedade (é ele quem cria a conta Google).
4. Domínio do checkout (por exemplo `sun.eduzz.com`) na **lista de permissão de domínios** do pixel, se a lista estiver ativa (senão a Meta bloqueia os eventos da Eduzz).

Se o aluno tem site e quer o pixel montado do zero ou consertado, avise que isso é a skill `rastreio-meta-triwer`, e que a Eduzz pode ser feita antes ou depois.

---

## Fase 1. Inventário dos produtos

Lista de cada produto (conteúdo) da Eduzz que vende e dos links de checkout de
cada um. Para cada link:

- Nome do produto e como o aluno chama esse link (ex.: "checkout do CPL").
- Integrações que já estão ligadas (as marcas verdes na tela de plataformas: Google Analytics, Google Analytics 4, Facebook, TikTok, Google Tag Manager, Google AdWords, HubSpot).
- IDs que estão preenchidos (pixel, GTM, UA, AdWords).
- O que o checkout carrega hoje (Modo 1: `references/verificacao-checkout.md`, "Conferir o checkout").

Grave a tabela em `memoria.md`. Pergunte ao aluno quais produtos estão ativos em
anúncio hoje: esses vão primeiro.

---

## Fase 2. Receita padrão (decidir com o aluno)

Mostre a tabela e explique cada decisão em uma frase. O padrão recomendado:

| Plataforma | Padrão | Por quê |
|---|---|---|
| Facebook (pixel + API de Conversões) | **Ligar**, com ID e token | É o que manda Iniciar finalização e Compra para a Meta |
| Google Analytics 4 | **Ligar**, com o `G-XXXXXXX` | Mede o checkout e a compra com valor |
| Google Analytics (Universal Analytics) | **Remover** | Parou de coletar em 2023; só ocupa espaço |
| Google Tag Manager | **Remover**, salvo motivo claro | Duplica Pixel e GA4 no checkout e pesa a página |
| Google AdWords | **Remover** se não há campanha no Google Ads | Sem campanha, só gera chamada à toa. Com campanha, mantenha e confira que a mesma conversão não existe também no GTM |
| TikTok e HubSpot | Só se o aluno usa | Mesmo motivo |

O aviso amarelo da Eduzz ("Você já possui o Google Tag Manager instalado... pode
causar duplicidade") é genérico e aparece sempre que há mais de uma plataforma.
Ele não diz que a duplicidade existe: quem diz é a verificação da Fase 4.

---

## Fase 3. Configurar produto por produto

Siga `references/passo-a-passo-produto.md` para cada produto. Ordem segura:
**primeiro preencher o Facebook e o GA4, depois remover o que sobra** (assim nunca
fica sem medição). Ao terminar cada produto, vá direto para a Fase 4 daquele
produto antes de passar ao próximo.

## Fase 4. Verificar o checkout

Siga `references/verificacao-checkout.md`: o que o checkout carrega, Eventos de
teste da Meta (Iniciar finalização e PageView ao abrir) e GA4 em tempo real.
Só marque o produto como concluído depois disso.

## Fase 5. Entrega

Entregue uma tabela por produto (o que ficou ligado, o que foi removido, resultado
do teste) e combine:

- **Primeira venda real:** o aluno avisa e você confere a **Compra** na Meta (valor e moeda) e no GA4.
- **Conferência em 48 horas** da nota de Iniciar finalização da compra e Compra no Gerenciador de Eventos.
- O que a Eduzz **não deixa configurar** (limites em `references/verificacao-checkout.md`) e o que perguntar ao suporte dela.

Antes de encerrar, leia `references/armadilhas.md`.
