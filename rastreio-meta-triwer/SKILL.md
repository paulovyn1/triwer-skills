---
name: rastreio-meta-triwer
description: >
  Configura (ou conserta) o rastreamento do Pixel da Meta com API de Conversões
  pelo servidor, Google Analytics 4 e Stape, tudo pelo Google Tag Manager, para
  que cada evento chegue à Meta uma vez só (sem duplicar), pelo navegador e pelo
  servidor, com nota de qualidade melhor. Trabalha em dois modos à escolha do
  aluno: Modo 1, o Claude assume o navegador e faz o passo a passo inteiro
  (recomendado); Modo 2, o Claude guia o aluno clique a clique. Use quando o
  aluno ou cliente pedir "configurar o pixel", "API de conversões", "CAPI",
  "Stape", "GTM server", "GTM servidor", "rastreamento da Meta", "melhorar a nota
  dos eventos", "qualidade da correspondência", "evento duplicado", "pixel
  duplicado", "o GA4 não mostra dados", "o pixel não dispara", "cobertura de
  eventos" ou mandar print do Gerenciador de Eventos com alerta. NÃO usar para
  configurar o pixel dentro da Eduzz (use eduzz-pixel-triwer), criar campanhas
  ou anúncios, nem para conversões do Google Ads.
compatibility: >
  Modo 1 precisa do Claude Code, Claude Desktop ou claude.ai com a extensão
  Claude in Chrome instalada e conectada. Modo 2 funciona em qualquer ambiente.
metadata: "v1.0.0, novembro 2026. Histórico em CHANGELOG.md."
---

# Rastreio Meta Triwer

Por que isto existe: o Pixel da Meta sozinho perde muita gente (bloqueador de
anúncio, iOS, navegador que apaga cookie). A Meta recomenda mandar o mesmo
evento duas vezes, pelo navegador e pelo servidor, com um **ID de evento
igual** nos dois, para ela juntar em um só. Quando o ID não bate, o evento vira
dois (inflado). Quando o servidor não manda nada, a "cobertura" fica baixa e a
Meta otimiza o anúncio com dado ruim.

Este é o caminho que a Triwer usou e mediu no próprio pixel: tudo por um Google
Tag Manager (GTM) no site, que manda uma cópia para um servidor (GTM servidor
no Stape), que repassa para a Meta (API de Conversões) e para o Google
Analytics 4. O mapa e o porquê de cada peça estão em `references/arquitetura.md`.

O aluno quase sempre é leigo. Explique cada coisa em uma frase simples antes de
pedir ou fazer, sem jargão solto. Idioma: português brasileiro.

---

## BOOT, executar sempre ao iniciar

0. **Verificação de versão:** leia o arquivo `VERSION` desta skill (ao lado do `SKILL.md`). Tente buscar `https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/rastreio-meta-triwer/CHANGELOG.md` com a ferramenta de acesso à web. Se não conseguir, não mencione nada e siga. Se a entrada mais recente do CHANGELOG remoto for igual à local, siga sem dizer nada. **Só se a remota for mais nova:** leia e siga `references/atualizacao-versao.md`.
1. **Memória:** leia `~/.claude/skills/rastreio-meta-triwer/memoria.md`, se existir. Ela guarda o modo escolhido, o site, os IDs (nunca o token), o que já foi feito e o que falta. Se não existir, rode o onboarding de `references/memoria-modelo.md`.
2. **Onboarding do aluno (opcional):** leia `~/.claude/skills/onboarding-triwer/memoria.md`, se existir. Dali saem nome e Instagram. Não pergunte de novo.

---

## Regras que valem nos dois modos

1. **Auditar antes de mexer.** Descubra o que já existe no site (pixel, GTM, plugin, GA4) antes de criar qualquer coisa. Duplicar é o erro mais comum.
2. **Ordem segura:** montar o caminho novo, testar com o código de teste da Meta, publicar, só então desligar o caminho antigo, e conferir de novo. Nunca desligue o que funciona antes de o novo estar confirmado.
3. **Confirmar antes de publicar, mexer em DNS ou desligar plugin.** Diga o que vai mudar, em uma frase, e espere o "pode".
4. **Senha, token, cartão e CAPTCHA são do aluno.** Você nunca digita nem lê em voz alta o token da API de Conversões, senha ou dado de pagamento, e nunca cria conta pelo aluno. O aluno copia o token na Meta e cola no GTM servidor. Depois você só confirma que o campo foi preenchido (tamanho, nunca o valor).
5. **Um PageView por visita.** É o critério de sucesso mais simples de explicar e de conferir.
6. **Registre em `memoria.md`** cada etapa concluída, os IDs e o que ficou pendente, para o aluno poder parar e voltar.

---

## Fase 0. Modo e ponto de partida

Explique em 3 linhas o que vamos montar (o mapa de `arquitetura.md`, em palavras simples) e ofereça os dois modos:

- **Modo 1, eu assumo o navegador (recomendado).** Eu abro as páginas, clico, crio as variáveis, tags e gatilhos e testo. Você faz só o que é seu: entrar nas contas, colar o token e aprovar as publicações. Fica mais rápido e com menos erro.
- **Modo 2, eu guio você.** Você faz cada clique e eu digo exatamente onde clicar, o que deve aparecer e o que fazer se não aparecer. Dá para mandar print a qualquer momento.

Recomende o Modo 1. Se escolher o Modo 1, confira que a extensão Claude in Chrome está conectada (se não estiver, explique como conectar ou ofereça o Modo 2). Siga `references/modo-navegador.md` ou `references/modo-guiado.md`, só o do modo escolhido.

Depois, numa mensagem só, descubra (pule o que a memória já tem):

1. Endereço do site e onde ele foi feito (WordPress, Elementor, página estática, Webflow, Framer, outro).
2. Onde o domínio é gerenciado (Registro.br, Cloudflare, GoDaddy, Hostinger, cPanel). Será preciso criar um subdomínio no Stape.
3. Já existe Pixel, GTM, GA4, Stape ou plugin de pixel (PixelYourSite, Facebook for WordPress, Site Kit)?
4. Onde o cliente compra (Eduzz, Hotmart, outro) e se o checkout é de outra empresa. O pixel do checkout é tratado em `eduzz-pixel-triwer`.
5. Quem tem acesso à Meta (Gerenciador de Eventos), ao Google (GTM e GA4) e ao painel do site.

---

## Fase 1. Auditoria (linha de base)

Descubra o estado atual e grave a linha de base em `memoria.md`:

- No site: o que carrega (Pixel, GTM, GA4, outros) e quantos PageView saem por visita. Modo 1: `references/fase-testes.md`, bloco "Conferir uma página". Modo 2: extensão Meta Pixel Helper e Tag Assistant.
- Na Meta: Gerenciador de Eventos, o pixel, PageView, Ver detalhes: total do navegador e do servidor, cobertura de eventos, desduplicação, nota de qualidade (EMQ) e o que falta. Anote também Iniciar finalização da compra e Compra.

Mostre ao aluno o resultado em linguagem simples (o que está bom, o que está duplicado, o que não existe).

---

## Fase 2. Contas e IDs

Junte, e grave sem o token: ID do pixel (conjunto de dados) da Meta, ID de métrica do GA4 (`G-XXXXXXX`), contêiner GTM web (`GTM-XXXXXXX`), contêiner GTM servidor, conta no Stape. Crie o que faltar (contas são criadas pelo aluno). Detalhes por plataforma nas fases abaixo.

## Fase 3. Meta

Siga `references/fase-meta.md`: ID do pixel, token da API de Conversões (o aluno gera e cola), código de teste, lista de permissão de domínios e desligar o "Rastreie eventos automaticamente sem código".

## Fase 4. Stape (servidor)

Siga `references/fase-stape.md`: contêiner GTM do tipo Servidor, contêiner no Stape, subdomínio próprio com HTTPS e o aviso do plano grátis (desativa sozinho após 2 semanas sem tráfego).

## Fase 5. GTM web

Siga `references/fase-gtm-web.md`: variáveis (ID de evento único, fbp, fbc, ID externo), tag do Google (GA4) apontando para o servidor, tag de page_view com ID de evento e tag do Pixel da Meta com o mesmo ID.

## Fase 6. GTM servidor

Siga `references/fase-gtm-servidor.md`: tag da API de Conversões (com o código de teste na primeira versão) e tag do GA4. Publicar.

## Fase 7. Site

Siga `references/fase-site.md`: colocar o GTM no site, desligar os pixels antigos e plugins duplicados, limpar cache. Opcional: carregar o GTM depois da página para ganhar velocidade.

## Fase 8. Teste e virada

Siga `references/fase-testes.md`: Eventos de teste da Meta (mesmo ID de evento no navegador e no servidor), GA4 em tempo real, conferência de rede, **remover o código de teste e republicar**, desligar o caminho antigo e conferir de novo.

## Fase 9. Entrega e acompanhamento

Entregue um resumo curto (o que foi configurado, os IDs, onde cada coisa mora, o que o aluno não pode desligar) e combine a conferência em 48 horas: cobertura de PageView acima de 75%, desduplicação sem alerta e nota de qualidade. Meta realista de nota, o que melhora e o que não depende de nós: `references/arquitetura.md`, seção "Metas realistas". Se o aluno vende por checkout de terceiros, encaminhe para `eduzz-pixel-triwer` ou explique que a mesma lógica vale para outros checkouts.

Antes de encerrar, leia `references/armadilhas.md` e confira que nenhuma se aplica.
