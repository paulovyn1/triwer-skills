# Fase 4. Stape (o servidor)

O Stape hospeda o GTM servidor. Você precisa de: um contêiner GTM do tipo
Servidor, um contêiner no Stape ligado a ele e um subdomínio seu apontando para
o Stape, com HTTPS.

## 4.1 Contêiner GTM do tipo Servidor (aluno entra, você cria)

1. `https://tagmanager.google.com`, na conta Google correta.
2. Conta do aluno, **Criar contêiner**, nome (ex.: "Servidor | seusite"), plataforma de destino **Servidor**.
3. Quando perguntar como provisionar, escolha **Provisionar servidor de tags manualmente** e copie a **Configuração do contêiner** (uma sequência longa). Ela liga o Stape a este contêiner.
4. Anote o ID do contêiner (`GTM-XXXXXXX`) em `memoria.md`.

## 4.2 Contêiner no Stape (o aluno cria a conta)

1. `https://app.stape.io`. A conta é criada pelo aluno.
2. **Criar contêiner** (Create container): nome, **local do servidor** o mais perto do Brasil que houver, cole a **Configuração do contêiner** do passo anterior, plano **grátis** (confirme com o aluno que ele escolheu o plano grátis e que não precisou de cartão; se pedir cartão ou cobrança, a decisão é só dele).
3. Anote o nome do contêiner.

## 4.3 Subdomínio próprio com HTTPS

Use um subdomínio simples como `stape.seudominio.com.br`. Não use o domínio raiz.

1. No contêiner do Stape, abra **Domínios** (ou "Custom domain") e adicione `stape.seudominio.com.br`.
2. O Stape mostra o(s) registro(s) DNS a criar (no caso da Triwer foi um **CNAME** apontando para o endereço que o Stape indica). Crie exatamente o que ele mostrar, no provedor do domínio (Registro.br, Cloudflare, GoDaddy, Hostinger, cPanel).
   - Modo 1: faça só se o aluno estiver logado no provedor e aprovar cada registro. Senão, ele cria.
   - Se o domínio usar Cloudflare, deixe o registro **sem proxy** (nuvem cinza) se o Stape pedir, senão o certificado não emite.
3. Espere o status ficar **Ativo** (pode levar de minutos a horas; resolvedor de DNS guarda "não existe" por um tempo, então teste de outra rede ou depois de um tempo).
4. Teste: abra `https://stape.seudominio.com.br/healthy`. Deve responder `ok`. Se aparecer erro de certificado, 404 ou 503, veja `armadilhas.md`.

## 4.4 Ligar o endereço no GTM servidor

No GTM servidor, **Administrador, Configurações do contêiner**, campo **URL do servidor de tags**: `https://stape.seudominio.com.br` (com `https`).

## 4.5 Avisos do plano grátis

- O contêiner **desativa sozinho** após cerca de 2 semanas sem receber requisição. Sintoma: HTTP 404/503 e certificado errado. Correção: no Stape, **Ativar** o contêiner. Para site com pouco tráfego, avise o aluno e anote a data de renovação.
- Limite de cerca de 10 mil requisições por mês: acompanhe em "Uso". Passando, o aluno decide sobre plano pago.
- No plano grátis não há registros (logs) das requisições. Por isso a conferência é feita pelo Meta (Eventos de teste) e pelo GA4 (Tempo real), nunca "olhando o Stape".
