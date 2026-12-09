# Regras de operação dos dois modos (Eduzz)

Lido na Fase 0. Leia só o bloco do modo escolhido.

## Modo 1: o Claude assume o navegador

Ferramentas: extensão Claude in Chrome (navegar, ler a página, localizar e
clicar, executar JavaScript, ler requisições de rede).

Antes de começar:

1. Confirme que a extensão está conectada. Se não estiver, peça para o aluno conectar ou ofereça o Modo 2.
2. O **aluno entra na Eduzz** (senha, código por e-mail, verificação). Se a página pedir login, pare e peça. Você nunca digita senha nem passa CAPTCHA.
3. Abra uma aba nova para o trabalho e feche as que abrir ao terminar.

O aluno faz, sempre: login, copiar o token na Meta e **colar no campo da Eduzz**,
aceitar termos. Você clica no campo, avisa "cole aqui, por favor" e depois só
confere que ficou preenchido (a tela mostra que há conteúdo), sem ler nem repetir.

Operação (aprendida na prática):

- Prefira localizar o elemento e clicar pela referência a clicar por coordenada. Se digitar em campo errado, apague na hora e avise o aluno.
- Campos de seleção às vezes não respondem ao clique: defina o valor por JavaScript e dispare `input` e `change`, e confirme na tela.
- Capturas de tela com escala reduzida (0,5); amplie só para ler detalhe.
- JavaScript que devolve cookie ou URL com parâmetros pode vir bloqueado: devolva só verdadeiro/falso, contagens e nomes sem a query.
- Leitura de requisições de rede: chame uma vez, recarregue a página, espere uns 6 a 8 segundos e leia filtrando.
- Antes de **salvar** a integração de um produto, diga o que vai mudar ("vou ligar o GA4 com o ID X e remover o Universal Analytics e o Tag Manager deste produto") e espere o "pode".
- Cache: depois de salvar na Eduzz, a página do checkout pode levar alguns minutos para refletir. Recarregue com janela anônima antes de concluir que falhou.

## Modo 2: o Claude guia, o aluno clica

1. **Um produto por vez e um passo por mensagem**, no máximo 3 microações.
2. Formato fixo: **Produto N de M, etapa**; o que vamos fazer e por quê, em uma frase; onde clicar (nome exato do que aparece na tela); o que deve ver; "Me diga **feito** ou mande um print".
3. Print é bem-vindo. Se mostrar token ou senha, peça para refazer cobrindo.
4. Se o aluno não achar um menu, peça print da tela inteira e localize na imagem. A Eduzz muda nomes e posições de tempos em tempos; confie no print.
5. O ID para colar e o token vão sempre em bloco separado, com o nome exato do campo. O token ele nunca manda no chat.
6. Se travar duas vezes no mesmo passo, ofereça trocar para o Modo 1.

Conferências que o aluno faz sozinho: extensão **Meta Pixel Helper** (vai mostrar
o pixel mas nenhum evento no checkout; é o esperado), aba **Eventos de teste** da
Meta e **Tempo real** do GA4.
