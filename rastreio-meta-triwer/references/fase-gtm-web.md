# Fase 5. GTM web (dentro do site)

Contêiner do tipo **Web** do aluno (se já existir um que carrega no site, use
esse; um site com dois GTM tende a duplicar tag). Crie tudo no **Espaço de
trabalho** e só publique no fim da fase, com confirmação do aluno.

Convenção de nomes (ajuda a achar depois): prefixo `00` para constantes e `01`
para o fluxo de PageView.

## 5.1 Variáveis

Em **Variáveis, Variáveis definidas pelo usuário, Nova**:

| Nome | Tipo | Valor |
|---|---|---|
| `00 - Meta - Pixel ID` | Constante | ID do pixel da Meta |
| `ID - GA4` | Constante | `G-XXXXXXX` (ID de métrica do GA4) |
| `00 - Domínio dos cookies` | Constante | `.seudominio.com.br` (com ponto no começo, o domínio raiz do site) |
| `event_id` | **ID de evento único** (Unique Event ID) | sem configuração |
| `(cookie)_fbp` | Cookie primário (1st party cookie) | nome do cookie: `_fbp` |
| `JS - fbc` | JavaScript personalizado | código abaixo |
| `JS - external_id` | JavaScript personalizado | código abaixo |

`JS - fbc` (usa o cookie `_fbc` e, se a pessoa veio de anúncio, monta o valor com
o `fbclid` da URL):

```js
function() {
  try {
    var m = document.cookie.match(/(?:^|;\s*)_fbc=([^;]+)/);
    if (m) { return decodeURIComponent(m[1]); }
    var q = location.search.match(/[?&]fbclid=([^&#]+)/);
    if (q) {
      var v = 'fb.1.' + Date.now() + '.' + q[1];
      document.cookie = '_fbc=' + v + ';path=/;max-age=7776000;domain={{00 - Domínio dos cookies}};SameSite=Lax';
      return v;
    }
  } catch (e) {}
  return undefined;
}
```

`JS - external_id` (código aleatório próprio, guardado 2 anos; não é dado
pessoal):

```js
function() {
  try {
    var m = document.cookie.match(/(?:^|;\s*)xid_rastreio=([^;]+)/);
    if (m) { return m[1]; }
    var a = new Uint8Array(12);
    crypto.getRandomValues(a);
    var id = 'x.' + Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
    document.cookie = 'xid_rastreio=' + id + ';path=/;max-age=63072000;domain={{00 - Domínio dos cookies}};SameSite=Lax';
    return id;
  } catch (e) {}
  return undefined;
}
```

O GTM troca `{{00 - Domínio dos cookies}}` pelo valor da constante antes de rodar.
Se o aluno testar em `localhost` ou domínio diferente, o cookie não grava (o
domínio precisa ser o do site).

## 5.2 Tags

Todas com o gatilho **All Pages** (Page View), exceto onde indicado.

**Tag 1, "01 | Google tag"**: tipo **Tag do Google**. ID da tag: `{{ID - GA4}}`.
Configurações: `server_container_url` = `https://stape.seudominio.com.br`
(com `https`, nunca `http`), `send_page_view` = `false`,
`first_party_collection` = `true`. Gatilho: **Initialization, All Pages**.

**Tag 2, "01 | GA4 - page_view"**: tipo **Evento do Google Analytics: GA4**.
Tag de configuração: a Tag 1. Nome do evento: `page_view`. Parâmetros do
evento:

| Parâmetro | Valor |
|---|---|
| `event_id` | `{{event_id}}` |
| `x-fb-ck-fbp` | `{{(cookie)_fbp}}` |
| `x-fb-ck-fbc` | `{{JS - fbc}}` |
| `external_id` | `{{JS - external_id}}` |

Esses nomes exatos (`x-fb-ck-fbp`, `x-fb-ck-fbc`) são os que a tag da API de
Conversões do Stape lê no servidor. Se mudar o nome, o fbp e o fbc deixam de
chegar à Meta.

**Tag 3, "01 | Meta Pixel - PageView"**: tipo **Pixel do Facebook** (modelo
oficial da Meta na Galeria de modelos). ID do pixel: `{{00 - Meta - Pixel ID}}`.
Evento: padrão **PageView**. Campo **ID do evento** (Event ID): `{{event_id}}`
(o mesmo valor da Tag 2; é isso que faz a Meta juntar navegador e servidor).
Correspondência avançada ligada: **ID externo** = `{{JS - external_id}}` (e
e-mail/telefone se houver variável com esses dados, com consentimento e política
de privacidade do aluno em ordem).

## 5.3 Testar antes de publicar

Botão **Visualizar** (Tag Assistant), abra o site e confira que as 3 tags
dispararam **uma vez** na carga da página. Se qualquer uma disparar duas
vezes, há outro GTM ou plugin duplicando (ver `fase-site.md`).

## 5.4 Publicar

Com a confirmação do aluno: **Enviar, Publicar**, nome da versão
("Rastreio Meta + GA4 via servidor") e uma descrição curta. Anote o número da
versão em `memoria.md`.

## 5.5 Eventos além do PageView (opcional, testar sempre)

O mesmo desenho serve para outros eventos do site (por exemplo `Lead` no envio
de formulário): um gatilho no GTM web, tag do Pixel com o evento padrão e um ID
de evento, e um evento GA4 (`generate_lead`) com o mesmo `event_id` para o
servidor repassar. Compra e Iniciar finalização normalmente vêm do checkout
(ver `eduzz-pixel-triwer`). Para cada evento novo, valide em Eventos de teste
que navegador e servidor chegam com o **mesmo nome e o mesmo ID**.
