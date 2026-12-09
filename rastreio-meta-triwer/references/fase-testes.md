# Fase 8. Teste e virada

A ordem importa. O caminho antigo só sai depois de o novo estar provado.

## 8.1 Conferir uma página (Modo 1)

Abra a página do aluno, espere uns 6 a 8 segundos e rode no JavaScript da página
(devolve só valores seguros):

```js
performance.getEntriesByType('resource').map(e => e.name)
  .filter(n => /gtm\.js|gtag\/js|stape|analytics\.google|fbevents|signals\/config|clarity\.ms\/tag|tiktok|pinterest|googleadservices|doubleclick/i.test(n))
  .map(n => { var u = new URL(n); return u.host + u.pathname + ' | id=' + (u.searchParams.get('id') || '') + ' | tid=' + (u.searchParams.get('tid') || '') + ' | en=' + (u.searchParams.get('en') || ''); })
  .join('\n')
```

Depois leia as requisições de rede filtrando por `collect` e por `facebook.com/tr`
(chame a leitura uma vez, **recarregue a página**, espere e leia de novo).

O esperado depois da virada:

- **Um** `facebook.com/tr` com `ev=PageView` e um `eid` (ID do evento).
- **Um** `stape.seudominio.com.br/g/collect` com `en=page_view` e o `tid` do GA4.
- Nenhum `analytics.google.com/g/collect` direto vindo do site (o GA4 sai pelo servidor).
- Um só `gtm.js` com o ID do contêiner do aluno.

Modo 2: o aluno abre F12, aba **Rede**, filtra por `collect` e por `tr?id=` e
conta. Ou usa Meta Pixel Helper (um pixel, um PageView) e Tag Assistant.

## 8.2 Eventos de teste da Meta (a prova da deduplicação)

1. Meta, Gerenciador de Eventos, o pixel, aba **Eventos de teste**.
2. **Servidor:** com o `Test ID` na tag do servidor, abra o site normalmente. O evento aparece com origem **Servidor** e o código de teste.
3. **Navegador:** escolha o canal **Site**, informe a URL, clique em **Eventos de Teste** (abre o site em modo de teste) e deixe a página carregar.
4. Confira, para o `PageView`:
   - aparecem **duas linhas**, uma de **Navegador** e outra de **Servidor**;
   - com a **mesma Identificação do evento**;
   - ambas **Processado**, e a Meta indica que foram **desduplicadas**.
5. Abra os detalhes do evento do servidor e veja os **Parâmetros de correspondência avançada**: IP, agente do usuário, `fbp` devem aparecer. `fbc` aparece quando a visita veio de anúncio (teste com `?fbclid=teste123` na URL). ID externo deve aparecer.

Se as duas linhas tiverem IDs **diferentes**, a Meta vai contar dois eventos. Veja
a tabela de problemas abaixo.

## 8.3 GA4

Analytics, propriedade do aluno, **Relatórios, Tempo real**: abra o site e
confira `page_view` (e `session_start`, `user_engagement`). Se a conta Google
logada não for a dona da propriedade, a propriedade nem aparece: troque de conta.
Confira que a visita conta **uma vez** (sem dobrar).

## 8.4 Virada (nesta ordem, com confirmação do aluno a cada passo)

1. **Remover o código de teste:** no GTM servidor, tag da Meta, esvazie o campo **Test ID**. Publicar nova versão.
2. Desligar o caminho antigo (plugins e pixels duplicados, `fase-site.md`, item 7.2).
3. Limpar o cache, abrir em janela anônima e refazer 8.1 e 8.3: um PageView, um GA4.
4. Anotar tudo em `memoria.md`.

Se o código de teste ficar ligado, os eventos do servidor continuam indo para a
aba de teste e **não contam** nos anúncios.

## 8.5 Conferência de 48 horas

Volte em 48 horas (o aluno pode pedir "conferir meu rastreamento") e leia no
Gerenciador de Eventos, PageView, Ver detalhes, comparando com a linha de base:

- eventos do navegador e do servidor;
- **cobertura de eventos** (meta: pelo menos 75%);
- **desduplicação** (sair do alerta);
- **nota de qualidade** e o percentual de cada dado.

Fale o que melhorou, o que não e por quê. Nota de PageView sem e-mail ou
telefone tem teto realista (ver `arquitetura.md`). Atenção ao Stape: precisa
receber tráfego, senão ele desativa em 2 semanas.

## Problemas comuns, de sintoma a causa

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `stape...` dá 404/503 ou erro de certificado | Contêiner do Stape desativado por inatividade, DNS ainda não propagou ou domínio com proxy | No Stape, Ativar; conferir o registro DNS; sem proxy no Cloudflare |
| Evento aparece no navegador mas não no servidor | `server_container_url` com `http` ou errado; versão do servidor não publicada; tag da Meta sem token ou com gatilho errado | Corrigir para `https`, publicar, conferir token (tamanho) e gatilho `page_view` |
| Dois PageView por visita | Plugin (PixelYourSite etc.) ou segundo GTM ou pixel no código | Desligar a duplicata (`fase-site.md` 7.2) |
| Desduplicação ruim (IDs diferentes) | Tag do Pixel sem `Event ID` ou usando outra variável que a tag do GA4 | As duas tags usam `{{event_id}}` |
| GA4 vazio ou só um pouco | Tag do GA4 do servidor sem gatilho de todos os eventos; ID de métrica errado; conta Google errada | Conferir 6.4 e a conta |
| GA4 com `page_view` dobrado | GA4 do plugin ou do checkout em paralelo ao do GTM | Deixar só um caminho por página |
| Eventos do servidor não contam nos anúncios | Test ID esquecido | Remover e republicar |
| `fbc` quase sempre ausente | Só existe quando a visita veio de anúncio (clique com `fbclid`) | Normal. Teste com `?fbclid=teste123` |
| Nota baixa mesmo com tudo certo | Sem e-mail e telefone no evento | Esperado para PageView. Melhora em eventos com formulário |
