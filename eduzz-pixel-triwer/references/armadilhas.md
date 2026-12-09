# Armadilhas reais (lidas na Fase 5, antes de encerrar)

Cada item aconteceu de verdade no checkout da Triwer.

1. **Produto errado.** O aluno salvou tudo certo em um produto e o checkout real continuou como antes, porque o link que o tráfego usa pertencia a outro produto. A integração é do produto, não do link. Sempre teste no **link real** e leia o `content_ids` nos Eventos de teste.
2. **GTM mantido no checkout.** O contêiner do GTM do site passou a carregar no checkout da Eduzz e mandou `page_view` pelo Stape ao mesmo tempo em que o GA4 da Eduzz mandava direto: a visita contou **duas vezes** no GA4. Remover o GTM do produto resolve.
3. **Google Ads em dobro.** A Eduzz tinha a conversão (mesmo ID e rótulo) e um contêiner de GTM tinha outra tag com o mesmo rótulo, disparando no **clique** do botão de pagar com valor fixo. A mesma conversão contada duas vezes, uma delas nem era venda. Se há campanha, deixe um só caminho, de preferência o da Eduzz (dispara na compra).
4. **Universal Analytics esquecido.** Ainda configurado (`UA-...`), sem coletar desde 2023. Remover só depois de preencher o GA4.
5. **Lista de permissão da Meta sem o domínio do checkout.** A Meta bloqueia o que não estiver na lista, sem aviso. Inclua o domínio do checkout (por exemplo `sun.eduzz.com`).
6. **Pixel Helper "sem evento" assusta.** No checkout da Eduzz os eventos da Meta saem pelo servidor. A extensão mostra o pixel e nenhum evento, e está certo. A prova está nos Eventos de teste.
7. **IP interno (`127.0.0.6`) no evento.** Em um checkout o IP chegava como endereço interno, em outro como o IP real. Verifique em cada link e leve ao suporte da Eduzz quando for o caso.
8. **Cache.** A página do checkout pode levar alguns minutos para refletir a mudança. Teste em janela anônima antes de concluir que falhou.
9. **Token colado fora do campo.** O token só vai no campo de API de Conversões da Eduzz e na tag do GTM servidor, nunca no chat, em planilha compartilhada ou em arquivo do site. Se vazar, gere outro na Meta.
10. **Tirar o Pixel do navegador pode baixar a nota.** Sem o GTM no checkout, visitante novo pode chegar sem `fbp`. Acompanhe a nota de Iniciar finalização por 48 horas depois da mudança e compare com a linha de base.
11. **Compra "testada" com dinheiro de verdade.** Não faça. A Compra só se confirma com venda real, avisada pelo aluno.
