# Fase 3. Meta (Gerenciador de Eventos)

Endereço: `https://business.facebook.com/events_manager2/` (conta de anúncios e
empresa do aluno). Os nomes de menu abaixo são os de hoje; se algo estiver em
outro lugar, ache pelo nome e não pelo caminho.

## 3.1 Achar o ID do pixel

Gerenciador de Eventos, **Conjuntos de dados**, escolha o pixel que os anúncios
usam. O número aparece abaixo do nome ("ID 123456789012345"). Grave em
`memoria.md`. Se houver mais de um pixel, confirme com o aluno qual é o dos
anúncios e use só esse.

## 3.2 Gerar o token da API de Conversões (o aluno faz)

1. No pixel, aba **Configurações**, seção **API de Conversões**.
2. Clique em **Gerar token de acesso** (em algumas contas está atrás de "Configurar manualmente").
3. Copiar. O token aparece só uma vez e é longo (cerca de 200 caracteres).
4. O aluno guarda num bloco de notas até colar no GTM servidor (Fase 6). **Você não lê, não imprime e não digita esse token.**

Se o token vazar (foi colado no chat, por exemplo), gere outro e apague o antigo.

## 3.3 Código de teste

Aba **Eventos de teste**. No bloco "Confirme se os eventos do seu servidor estão
configurados corretamente" aparece um código no formato `TEST12345`. Grave em
`memoria.md` como **temporário**: ele entra na tag do servidor na primeira
versão e **precisa sair** antes da versão final (ver `fase-testes.md`).

## 3.4 Lista de permissão de domínios

Configurações do pixel, **Lista de permissão de domínios** (ou "Restringir
domínios"). Com a lista ativa, a Meta bloqueia evento vindo de domínio que não
está nela. Antes de ativar ou editar, olhe a lista dos domínios que já mandam
eventos (aba Visão geral ou Diagnóstico) e confirme com o aluno **um por um**.
Sempre inclua:

- o domínio do site (o domínio raiz cobre os subdomínios, como `aluno.` e `pixel.`);
- o domínio do checkout (por exemplo `sun.eduzz.com`, `pay.hotmart.com`).

Domínio esquecido aqui deixa de mandar evento, sem aviso. Se o aluno não
reconhecer um domínio da lista, não inclua e anote como pendência.

## 3.5 Desligar o rastreio automático sem código

Configurações do pixel, **Rastreie eventos automaticamente sem código** (a Meta
adivinha cliques e formulários). Desligue. Ele cria eventos soltos que poluem as
métricas (por exemplo Login, Pesquisar, AddToCart sem sentido) e atrapalha a
nota. Os eventos que importam virão pelo GTM.

## 3.6 Linha de base

Visão geral, evento **PageView**, **Ver detalhes**: total do navegador e do
servidor, **Cobertura de eventos**, **Desduplicação de evento** e **Qualidade da
correspondência de eventos** (nota e percentual de e-mail, telefone, fbc, fbp,
ID externo). Repita para **Iniciar finalização da compra** e **Compra**. Grave
a foto do "antes" em `memoria.md`. Sem ela não dá para provar a melhora.
