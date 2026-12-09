# Fase 7. O site

## 7.1 Instalar o GTM web

- **WordPress:** plugin **GTM4WP** (Google Tag Manager for WordPress), Configurações, campo **Google Tag Manager ID** com `GTM-XXXXXXX` (um só ID, sem vírgula). Alternativa: colar os dois trechos do GTM (um no `<head>`, outro logo após `<body>`) pelo tema ou por plugin de scripts de cabeçalho.
- **Página estática, HTML, Webflow, Framer, Elementor/Wix:** cole os dois trechos do GTM (GTM, Administrador, Instalar o Google Tag Manager) nas áreas de código do cabeçalho e do corpo.

## 7.2 Desligar a duplicação (o passo que mais erra)

Antes de desligar qualquer coisa, confirme que o caminho novo já está
publicado e passou nos testes. Depois, procure e desligue o que mandava Pixel ou
GA4 por outro caminho:

- **PixelYourSite** (e versões PRO): desligar o Pixel da Meta, a API de Conversões do plugin, o GA4, o Google Ads e os **eventos automáticos** (links, vídeo, formulário, download, tel, e-mail, comentário). Pausar a atualização automática do plugin se for mexer em versão.
- **Facebook for WordPress / Meta pixel do tema ou do construtor** (Elementor, Divi, Wix): remover o ID do pixel de lá.
- **Site Kit, MonsterInsights ou outro GA4**: se o GA4 já sai pelo GTM servidor, o do plugin duplica `page_view`.
- **Segundo GTM** no mesmo site: tire do GTM4WP e do tema. Dois GTM = tags carregando duas vezes.
- **Pixel colado direto no código** do tema ou de páginas avulsas.
- **Google Ads com ID de conversão inválido** no plugin (já aconteceu de dois IDs de contêiner ficarem colados num campo): desligar se não houver campanha no Google Ads.

Se um plugin guarda **um recurso que o aluno usa** (por exemplo, formulário
que ele mesmo configurou no plugin), não desligue o plugin inteiro: desligue só
as saídas de pixel.

## 7.3 Cache

Depois das mudanças, limpe o cache do site (WP Rocket, LiteSpeed, Cloudflare) e
teste em janela anônima. O navegador guarda o `gtm.js` por cerca de 15 minutos.

## 7.4 Opcional: carregar o GTM depois da página (mais velocidade)

O GTM com várias tags pesa no carregamento. Em um teste da Triwer, adiar tudo
para depois do carregamento baixou o LCP de 4,2 s para 1,7 s no celular. O
preço: quem sai da página em menos de uns 3 segundos pode não ser contado.
Só faça se o aluno quiser e entender isso. Em vez de colar o snippet padrão do
GTM no `<head>`, cole este (troque `GTM-XXXXXXX`):

```html
<script>
(function () {
  var feito = false;
  function carregar() {
    if (feito) return; feito = true;
    (function (w, d, s, l, i) {
      w[l] = w[l] || [];
      w[l].push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
      var f = d.getElementsByTagName(s)[0], j = d.createElement(s);
      j.async = true; j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i;
      f.parentNode.insertBefore(j, f);
    })(window, document, 'script', 'dataLayer', 'GTM-XXXXXXX');
  }
  ['pointerdown', 'keydown'].forEach(function (n) {
    window.addEventListener(n, carregar, { once: true, capture: true });
  });
  setTimeout(carregar, 3000);
  window.addEventListener('load', function () {
    if ('requestIdleCallback' in window) window.requestIdleCallback(carregar, { timeout: 1000 });
    else setTimeout(carregar, 200);
  });
})();
</script>
```

Mantenha o trecho `<noscript>` do GTM logo após `<body>`. Depois de colar, repita
`fase-testes.md`: um PageView por visita.
