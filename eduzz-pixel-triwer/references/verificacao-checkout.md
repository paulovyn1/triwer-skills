# Verificação do checkout

Faça para **cada link de checkout** de cada produto, depois de salvar. O produto
só é marcado como concluído depois disso. Use o link real que o cliente usa.

## A. O que o checkout carrega (Modo 1)

Abra o link do checkout, espere uns 6 a 8 segundos e rode no JavaScript da
página (devolve só valores seguros):

```js
performance.getEntriesByType('resource').map(e => e.name)
  .filter(n => /gtm\.js|gtag\/js|stape|analytics\.google|clarity\.ms\/tag|fbevents|signals\/config|tiktok|pinterest|googleadservices|doubleclick|pixel\.eduzz/i.test(n))
  .map(n => { var u = new URL(n); return u.host + u.pathname + ' | id=' + (u.searchParams.get('id') || '') + ' | tid=' + (u.searchParams.get('tid') || '') + ' | en=' + (u.searchParams.get('en') || ''); })
  .join('\n')
```

Para ver os envios, leia as requisições de rede filtrando por `collect` (chame
uma vez, recarregue, espere e leia de novo).

**Resultado esperado com a receita padrão:**

- `www.googletagmanager.com/gtag/js` com o `id=G-XXXXXXX` do aluno (é o GA4 da Eduzz).
- **Uma** chamada `analytics.google.com/g/collect` com `tid=G-XXXXXXX` e `en=page_view`.
- Nenhum `gtm.js` (se não decidiu manter o GTM), nenhum `UA-`, nenhum `googleadservices` ou `doubleclick` (se removeu o AdWords), nenhum `tiktok` ou `pinterest`.
- `pixel.eduzz.info/pixel/checkout` (script da Eduzz). Pode aparecer também `pixel.eduzz.com/render/pixel/...`.
- **Nenhum `fbevents.js` e nenhum `facebook.com/tr`** no navegador. Isso é o normal: a Eduzz manda os eventos da Meta pelo servidor dela. O Meta Pixel Helper mostra o pixel mas "nenhum evento", e está certo.

Sinais de problema:

- Dois `collect` de GA4 com `en=page_view` (um pelo GTM/Stape e outro direto) ou um `gtm.js` presente: GA4 duplicado, remover o GTM do produto.
- `gtag/js` com outro ID ou sem GA4: a integração não está nesse produto (editou o produto errado) ou o cache ainda não atualizou.
- Nenhum script `pixel.eduzz`: link de outro produto ou integração vazia.

## B. Eventos de teste da Meta (a prova do Iniciar finalização)

1. Meta, Gerenciador de Eventos, o pixel, aba **Eventos de teste**.
2. Canal **Site** (selecione o canal se aparecer "Selecionar o canal"), cole a URL do checkout e clique em **Eventos de Teste**. O checkout abre em outra aba em modo de teste. Modo 2: o aluno faz o mesmo.
3. Espere uns segundos e confira na lista que chegaram **Iniciar finalização da compra** e **PageView**, **Processado**, com a mesma Identificação do evento e a hora de quando a página abriu. Não precisa preencher nem clicar em nada.
4. Abra o evento e leia os parâmetros:
   - `content_ids` e `product_id`: o ID do conteúdo que a Eduzz associa àquele link. Use para ter certeza de que é o produto certo.
   - `client_ip_address`: deve ser o IP real do visitante. Se aparecer algo como `127.0.0.6` (endereço interno), a Eduzz está mandando um IP que não serve para a Meta reconhecer a pessoa. Anote e leve ao suporte da Eduzz (item "Perguntas para a Eduzz").
   - `fbp` e agente do usuário.
   - **Parâmetros de correspondência avançada:** só IP e agente do usuário até a pessoa preencher dados. É o limite da integração.
5. O PageView da Eduzz aparece como **Evento personalizado**. Anote; não tem como mudar daqui.

## C. GA4 em tempo real

Analytics, propriedade do aluno, **Relatórios, Tempo real**: abra o checkout e
veja `page_view`. Confira que conta **uma** visita, não duas.

## D. A Compra (só com venda real)

Não se testa com pagamento. Combine com o aluno de avisar na primeira venda de
cada produto. Então confira:

- Meta, o pixel, **Compra**: apareceu um evento novo, com **valor** e **moeda** (BRL), sem duplicar.
- GA4: evento `purchase` com valor.
- Se a Compra veio sem valor, volte à opção de enviar valor em Configurações adicionais do Facebook (passo 2.4 de `passo-a-passo-produto.md`).

## O que a Eduzz não deixa configurar (limites conhecidos)

- Não há opção de **correspondência avançada** (e-mail, telefone e nome com hash): a nota de Iniciar finalização e Compra depende do que a Eduzz envia.
- Com o GTM fora do checkout, **nenhum Pixel do navegador** carrega ali. A Eduzz manda o `fbp` do cookie que a pessoa já tinha; visitante novo pode chegar sem `fbp`. Se a nota de Iniciar finalização cair depois da mudança, uma alternativa é manter o GTM do aluno no checkout com as tags de GA4 e Pixel bloqueadas para o domínio do checkout (para não duplicar); teste sempre em Eventos de teste.
- A conversão aparece com o ID do conteúdo da Eduzz em `content_ids`. Se o aluno trocar o link de checkout e o conteúdo for outro, o ID muda nos relatórios.

## Perguntas para o suporte da Eduzz

1. O IP que vai no evento da API de Conversões é o do visitante? (se vier um endereço interno)
2. Na Compra, vão e-mail, telefone e nome do comprador com hash? E `fbc`?
3. É possível ligar a correspondência avançada na integração do Facebook?
4. A Compra é enviada pelo navegador, pelo servidor ou pelos dois? Há ID de evento para desduplicar?
