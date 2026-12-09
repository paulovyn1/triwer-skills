# Passo a passo por produto

Repita para cada produto. Os nomes abaixo são os que apareciam na tela da Eduzz
no teste da Triwer (novembro de 2026). Se a tela do aluno estiver diferente,
confie no que está na tela e, no Modo 2, peça print.

## 1. Abrir a integração de pixel do produto

1. Entrar na Eduzz (a Órbita do produtor) e abrir o **produto** (o "conteúdo") que vai ser configurado.
2. Ir para a configuração do **checkout** do produto: é a tela onde aparece o link do checkout (algo como `eduzz.com/XXXXXXXXXX`, com ícone de copiar) e o botão **Personalizar Checkout**.
3. Rolar até **Opções Avançadas** e abrir **Pixel de Rastreamento**.
4. Abre uma janela "Selecione a plataforma que deseja cadastrar o pixel" com as plataformas: Google Analytics, Google Analytics 4, Facebook, TikTok, Google Tag Manager, Google AdWords e HubSpot. As que já estão ligadas têm um **check verde**. Anote quais estão ligadas antes de mexer.

**Atenção ao produto certo.** A integração é do produto, não do link. Se o produto
tem mais de um checkout, veja no título e no ID qual produto é dono do link que
vai receber o tráfego (a verificação da Fase 4 confirma). Já aconteceu de o aluno
configurar o produto errado: a tela mostrava tudo certo e o checkout real não
mudava.

## 2. Facebook (pixel e API de Conversões)

1. Clique em **Facebook**.
2. **ID do Pixel do Facebook:** cole o ID do pixel (só números).
3. Abra **Configurações de API de Conversões**, localize o campo do token de acesso e peça ao aluno para **colar o token** da API de Conversões. (O token é o mesmo gerado na Meta, Gerenciador de Eventos, o pixel, Configurações, API de Conversões, Gerar token de acesso.)
4. Abra **Configurações adicionais** e defina em quais páginas o pixel vale: marque a **Página do Checkout** e **todas as páginas de obrigado** que existirem (cartão, boleto, Pix, visualização de boleto). Se houver opções de **campanha de origem** (UTM) e de **enviar o valor da compra**, deixe ligadas: a Compra sem valor atrapalha o ROAS.
5. **Salvar.**

O aviso amarelo sobre duplicidade com o GTM pode aparecer. Ele some depois de
remover o GTM (passo 5).

## 3. Google Analytics 4

1. Volte à lista e clique em **Google Analytics 4**.
2. **ID do Google Analytics G4:** cole o `G-XXXXXXX`.
3. Em **Configurações adicionais**, marque a Página do Checkout e as páginas de obrigado, igual ao Facebook.
4. **Salvar.**

Onde achar o ID: Analytics, Administrador, **Fluxos de dados**, o fluxo da web,
**ID da métrica**. Cuidado para pegar o ID do fluxo certo (o mesmo que o site do
aluno usa), senão o checkout vai para uma propriedade e o site para outra.

## 4. Universal Analytics

Se o **Google Analytics** (o antigo, com ID `UA-...`) estiver ligado, abra e use o
ícone de **lixeira** para remover a integração. Só faça depois de o GA4 estar
salvo (passo 3), para não abrir um buraco na medição. O Universal Analytics
parou de coletar em 2023.

## 5. Google Tag Manager

Se o **Google Tag Manager** estiver ligado, abra, anote o ID (`GTM-...`) em
`memoria.md` e remova com a lixeira, **a menos que** o aluno tenha um motivo
claro para manter (por exemplo, uma tag que só existe nesse contêiner e que ele
usa). Antes de remover, abra esse contêiner no GTM e veja o que ele dispara:

- Se for Pixel da Meta ou GA4, o Facebook e o GA4 da Eduzz já cobrem: remover.
- Se tiver tag de plataforma que o aluno não usa (TikTok, Pinterest), remover.
- Se tiver conversão do Google Ads, ver o item 6.

Quem mantém o GTM no checkout recebe tudo em dobro: Pixel e GA4 saem pelo GTM
e pela integração. Se mantiver, restrinja as tags de Pixel e de GA4 do GTM
para **não** dispararem no domínio do checkout (condição de nome de host).

## 6. Google AdWords

Se está ligado e o aluno **não** roda Google Ads, remova com a lixeira. Se roda
campanha no Google Ads, mantenha e confira que a mesma conversão **não** existe
também numa tag de GTM (senão conta duas vezes; já aconteceu de a tag do GTM
disparar no clique do botão de pagar, com valor fixo, e a da Eduzz na compra).

## 7. TikTok e HubSpot

Só mantenha se o aluno usa. Senão, remova.

## 8. Conferir a tela de plataformas

Na janela inicial, os checks verdes devem ficar só em **Facebook** e **Google
Analytics 4** (mais o que o aluno tenha decidido manter). Feche e siga para a
verificação do checkout (`verificacao-checkout.md`) antes de passar ao produto
seguinte.
