# Fase 6. GTM servidor

Contêiner do tipo **Servidor**, o mesmo que está ligado ao Stape. Crie no
**Espaço de trabalho** e publique no fim, com confirmação do aluno.

## 6.1 Confirmar o cliente

Em **Clientes** deve existir o cliente **GA4** (Google Analytics: GA4 (Web)).
Ele recebe a mensagem que a Tag 1 do GTM web manda para
`https://stape.seudominio.com.br/g/collect` e entrega os dados às tags do
servidor. Se não existir, crie.

## 6.2 Variável

**Variáveis, Nova**: nome `ED - external_id`, tipo **Dados do evento** (Event
Data), caminho da chave: `external_id`.

## 6.3 Tag da API de Conversões da Meta

1. **Tags, Nova, Descobrir mais tipos de tag na Galeria da comunidade**, procure **Facebook Conversion API** (autor Stape, `stape-io`) e adicione.
2. Configure:
   - **Event Name Setup Method:** `Inherit from client` (usa o nome do evento que o cliente GA4 recebeu e converte para o padrão da Meta; `page_view` vira `PageView`).
   - **API Access Token:** o token (o aluno cola, ver abaixo).
   - **Pixel ID:** o ID do pixel.
   - **Test ID:** o código `TEST...` da Meta, **só nesta primeira versão**.
   - Marque **Generate _fbp cookie** e **Enable Event Enhancement**.
   - Em dados do usuário, **External ID** = `{{ED - external_id}}`.
3. Nome: `01 | Meta CAPI - eventos do site (Stape)`.
4. Gatilho: o gatilho padrão **All Pages** (dispara em `page_view`).

**O token é do aluno colar.** Modo 1: você abre a tag, clica no campo e pede
"cole o token aqui, por favor". Se o GTM não deixar salvar com o campo
vazio, deixe um texto provisório `COLE_O_TOKEN_AQUI`, **avise o aluno em letras
claras que não pode publicar assim** e confirme (pelo tamanho do campo, nunca
pelo valor) que ele colou o token real antes de qualquer publicação.

## 6.4 Tag do GA4 no servidor

1. **Tags, Nova**, tipo **Google Analytics: GA4**.
2. **ID de métrica:** `G-XXXXXXX`.
3. Nome: `02 | GA4 - todos os eventos (Stape)`.
4. Gatilho: **Personalizado** (Custom) que dispare em **todos os eventos** do cliente GA4. Crie o gatilho "Todos os eventos" sem condição de nome de evento.

## 6.5 Testar e publicar

1. **Visualizar** (modo de depuração do servidor), abra o site em outra aba e confira que chega `page_view`, que a tag da Meta disparou (status 200) e que a do GA4 também.
2. **Enviar, Publicar** a versão com o Test ID (versão de teste). Siga `fase-testes.md` e só depois publique a versão final (sem o Test ID).
3. Anote os números das versões.

## 6.6 Como o aluno descobre se deu certo

O Stape grátis não mostra registros. A prova está na Meta (Eventos de teste:
"Servidor" ao lado de "Navegador" com o mesmo ID) e no GA4 (Tempo real).
