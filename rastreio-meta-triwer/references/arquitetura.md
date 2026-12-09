# Arquitetura: quem faz o quê e por quê

## O mapa

```
Visitante abre o site
   │
   ▼
GTM web (dentro do site)
   ├─► Pixel da Meta, no navegador ──────────────► Meta  ┐ mesmo ID de evento:
   └─► mensagem para o seu servidor (Stape)               │ a Meta junta em UM evento
          │                                               │
          ▼                                               │
     GTM servidor (hospedado no Stape)                    │
          ├─► API de Conversões (servidor) ─────► Meta  ┘
          └─► Google Analytics 4
```

Em palavras simples: o site avisa duas vezes que a pessoa chegou, uma direto da
máquina dela (Pixel) e outra por um servidor seu (API de Conversões). Como as
duas avisam com o mesmo "número de série" do evento, a Meta entende que é o
mesmo acontecimento e conta uma vez. Se o navegador da pessoa bloquear o Pixel,
o aviso do servidor ainda chega.

## Peças

| Peça | O que é | Para que serve |
|---|---|---|
| Pixel da Meta (conjunto de dados) | O "contador" da Meta, identificado por um número | Recebe os eventos |
| GTM web | Caixa de ferramentas dentro do site (Google Tag Manager) | Dispara o Pixel e a mensagem ao servidor sem mexer no código do site |
| Stape | Empresa que hospeda o servidor | Mantém o GTM servidor no ar |
| GTM servidor | Segunda caixa de ferramentas, no servidor | Recebe a mensagem, completa com dados e repassa à Meta e ao GA4 |
| API de Conversões (CAPI) | Entrada da Meta para eventos vindos de servidor | Recebe o evento do servidor, com o token |
| GA4 | Google Analytics 4 | Mede visitas e comportamento |
| Subdomínio do servidor | Ex.: `stape.seudominio.com.br` | Faz o servidor parecer parte do seu site (cookies próprios e menos bloqueio) |

## Regras que fazem a deduplicação funcionar

1. O **nome do evento** é o mesmo nos dois caminhos (`PageView` no Pixel e no servidor).
2. O **ID do evento** é o mesmo. No GTM web, a variável do tipo "ID de evento único" gera um valor por evento, e as duas tags (Pixel e page_view do GA4) leem o mesmo valor. O GTM servidor repassa esse `event_id` para a Meta.
3. Os dois chegam em até 48 horas um do outro (na prática, ao mesmo tempo).

## Dados que melhoram a "nota de qualidade" (EMQ)

A Meta tenta reconhecer a pessoa pelos dados que acompanham o evento. Quanto mais, melhor a nota:

| Dado | De onde vem | Observação |
|---|---|---|
| IP e navegador (user agent) | Do próprio acesso | Já vão sozinhos |
| `fbp` | Cookie criado pelo Pixel | Vai pelo servidor com o parâmetro `x-fb-ck-fbp` |
| `fbc` | Vem do `fbclid` quando a pessoa clicou em um anúncio | Só existe em visita que veio de anúncio; vai com `x-fb-ck-fbc` |
| ID externo | Código aleatório próprio, guardado em cookie | Reconhece a mesma pessoa em várias visitas. Não é dado pessoal |
| E-mail e telefone | Formulário ou checkout | Sobem muito a nota, mas só existem quando a pessoa informa (cuidado com LGPD) |

## Metas realistas

- **Cobertura de eventos** (quanto do navegador também chega pelo servidor): a Meta recomenda pelo menos 75%.
- **Desduplicação:** sair do alerta "não atende às melhores práticas".
- **Nota de qualidade do PageView:** sem e-mail ou telefone, o teto realista fica em torno de 6 a 7. Passar disso depende de formulário com e-mail/telefone. Prometer 9 para PageView sem dado de contato é enganar o aluno.
- **Iniciar finalização da compra e Compra:** quem envia é o checkout (Eduzz, Hotmart...). A nota depende do que a plataforma manda. Veja `eduzz-pixel-triwer`.

## Custos e limites (conferir no site de cada um, valores mudam)

- GTM e GA4: grátis.
- Stape: plano grátis com cerca de 10 mil requisições por mês, e o contêiner **desativa sozinho** depois de cerca de 2 semanas sem tráfego. Site pequeno costuma caber; se passar do limite, o aluno decide sobre plano pago. Nunca assine plano pelo aluno.
- API de Conversões: sem custo.
