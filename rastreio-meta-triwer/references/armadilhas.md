# Armadilhas reais (lidas na Fase 9, antes de encerrar)

Cada item aconteceu de verdade no pixel da Triwer. Confira se algum se aplica.

1. **Stape desativado por inatividade.** O contêiner grátis ficou meses parado, o servidor passou a responder 404/503 com certificado padrão do provedor, e **nada** chegava à Meta. A tag no GTM web estava perfeita. Sempre abra `https://stape.seudominio.com.br/healthy` antes de culpar o resto.
2. **`http` no lugar de `https`.** O `server_container_url` da tag Google do GTM web apontava para `http://stape...`. O servidor só atende `https`. A tag parece correta e nada chega. O navegador ainda pode usar a versão antiga do `gtm.js` por cerca de 15 minutos: teste em janela anônima.
3. **Servidor GTM sem nenhuma tag.** O contêiner servidor existia e recebia a mensagem, mas não tinha tag da Meta nem do GA4: o dado "morria" lá. Confira que o servidor tem as duas tags publicadas.
4. **PageView em dobro.** Plugin do WordPress mandando um PageView (com ID aleatório) e o GTM mandando outro (com ID do GTM). A Meta conta dois, porque os IDs não batem. Um PageView por visita, de uma origem só.
5. **Dois GTM no mesmo site.** Um GTM antigo ainda carregando tags velhas (TikTok, Pinterest, conversão do Google Ads) que o aluno nem usa mais. Se o aluno não anuncia naquela plataforma, tire a tag e o contêiner da página.
6. **Google Ads com ID inválido no plugin.** Dois IDs de contêiner colados no mesmo campo geraram dezenas de chamadas inválidas por página. Se não há campanha de Google Ads, desligue a integração.
7. **GA4 pelos dois lados.** O site mandando GA4 pelo GTM servidor e o checkout (ou um plugin) mandando GA4 direto: o `page_view` dobra. Um caminho por página.
8. **Lista de permissão sem o domínio do checkout.** Ao ativar a lista, qualquer domínio que não estiver nela para de mandar evento, sem aviso. Inclua o checkout antes.
9. **Token no lugar errado.** Token da API de Conversões nunca vai no GTM web, em plugin de terceiros colado em chat ou em arquivo do site. Só no campo do GTM servidor. Se vazar, gere outro.
10. **Texto provisório no token.** Para salvar a tag, usar `COLE_O_TOKEN_AQUI` funciona, mas **publicar assim** quebra o envio. Confira pelo tamanho do campo, nunca pelo valor.
11. **Código de teste esquecido.** Com o Test ID ligado, o servidor manda para a aba de teste e não para os anúncios.
12. **Conta Google errada.** Quem tem várias contas abre GTM e GA4 em uma e não acha o contêiner ou a propriedade. O endereço do Google tem `authuser=N`.
13. **Rastreio automático da Meta ligado.** Criou eventos soltos (Login, Pesquisar, AddToCart) e um evento `InternalClick` de plugin com nota 4,4. Desligar e usar só eventos do GTM.
14. **Cache do `gtm.js`.** Publicar e testar na mesma aba sem forçar recarga leva à conclusão errada. Teste em janela anônima.
15. **Cookie no domínio errado.** `fbc` e `external_id` gravados com `domain=` diferente do site não persistem. A constante `00 - Domínio dos cookies` precisa ser o domínio raiz com ponto (`.seudominio.com.br`).
16. **Prometer nota alta de PageView.** Sem e-mail e telefone, o teto realista é 6 a 7. Combine a expectativa antes, não depois.

## Privacidade (LGPD)

- O ID externo desta skill é um código aleatório, não identifica a pessoa por si.
- E-mail e telefone são dados pessoais. Só envie com o consentimento previsto na política de privacidade do aluno, e com hash (a Meta e o Stape fazem o hash).
- O aluno precisa ter aviso de cookies e política de privacidade no site, conforme o negócio dele exige. Isso é responsabilidade dele; avise, não decida por ele.
