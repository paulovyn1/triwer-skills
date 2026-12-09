# Modo 1: o Claude assume o navegador

Lido na Fase 0 quando o aluno escolhe o Modo 1. Você faz o trabalho pelas
ferramentas da extensão Claude in Chrome (navegar, ler a página, clicar,
executar JavaScript, ler requisições de rede). O aluno só entra nas contas,
cola o token e aprova as publicações.

## Antes de começar

1. Confirme que a extensão está conectada (liste as abas do grupo). Se não estiver, peça para o aluno abrir o Chrome, entrar na extensão e conectar, ou ofereça o Modo 2.
2. Peça para o aluno **entrar nas contas** em abas do Chrome: Meta (Gerenciador de Eventos), Google (a conta certa do GTM e do GA4), Stape e o painel do site (WordPress ou outro). Quem digita senha e passa por CAPTCHA ou verificação em duas etapas é o aluno. Se uma página pedir login, pare e peça.
3. **Confira a conta Google.** Quem tem várias contas no Chrome costuma abrir GTM/GA4 na conta errada. Leia o e-mail da conta no canto da página antes de criar qualquer coisa. Se o contêiner ou a propriedade não aparecer, provavelmente é outra conta (o endereço do Google tem `authuser=N`).
4. Abra uma aba nova para o trabalho e feche as que você abrir ao terminar. O grupo de abas some quando a última fecha.

## O que o aluno faz, sempre

- Entrar em conta, senha, verificação em duas etapas, CAPTCHA.
- **Copiar o token da API de Conversões na Meta e colar no GTM servidor.** Você clica no campo, avisa "cole aqui, por favor", e depois só confere que o campo tem conteúdo (por exemplo, 200 caracteres), nunca o valor.
- Aceitar termos, escolher ou pagar plano, criar conta (Stape, Google, Meta).
- Criar o registro no provedor de domínio se você não tiver acesso, ou aprovar cada registro se tiver.

## O que você nunca faz, mesmo que o aluno peça

Digitar senha ou token em qualquer campo, ler o token em voz alta, imprimir o token em arquivo ou resposta, passar CAPTCHA, pagar.

## Antes de cada publicação

Mostre ao aluno o resumo: "Vou publicar a versão X do contêiner Y com estas N mudanças: ... Pode?". Espere o "pode". Vale para: publicar versão do GTM web e do servidor, mexer em DNS, desligar plugin ou pixel antigo, alterar lista de permissão da Meta.

## Dicas de operação (aprendidas na prática)

- **Prefira localizar o elemento e clicar pela referência** (ferramenta `find` e depois clique pela referência) a clicar por coordenada. Coordenada erra e pode digitar no campo errado. Se digitar em campo errado, apague na hora e avise.
- **Selects do GTM** nem sempre respondem ao clique. Se o menu não abrir, defina o valor por JavaScript (`select.value = ...` e dispare os eventos `input` e `change`) e confirme na tela.
- **Capturas de tela:** use escala reduzida (0,5) para ver o estado e escale só quando precisar ler detalhe. Telas grandes podem travar.
- **O resultado de JavaScript que contém cookie ou parte de URL com parâmetros pode vir bloqueado.** Devolva só resultados seguros (verdadeiro/falso, contagem, nomes de arquivo sem a query).
- **Para ler requisições:** a leitura só começa quando você a chama pela primeira vez. Chame uma vez, recarregue a página, espere uns 6 a 8 segundos e leia de novo filtrando pelo trecho que importa (`collect`, `facebook.com/tr`).
- **Cache do GTM:** o navegador guarda o `gtm.js` por cerca de 15 minutos. Depois de publicar, teste em janela anônima ou force a recarga (`fetch(url, {cache:'reload'})`) antes de concluir que "não funcionou".
- **Uma aba, um assunto.** Não reaproveite a aba do GTM para abrir a Meta: o aluno perde o lugar. Abra outra.
- Ao terminar cada fase, diga em uma frase o que ficou pronto e atualize `memoria.md`.

## Se algo não responder

Tire uma captura, descreva o que viu em linguagem simples e, se ficar travado duas vezes seguidas no mesmo passo, ofereça a passagem desse passo para o Modo 2 (o aluno faz, você orienta) em vez de insistir.
