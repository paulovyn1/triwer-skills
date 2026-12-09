# Conectar sua API do Notion (passo a passo)

Para quem aceitou ativar o modo script. Leva uns 5 minutos e é feito uma vez só. Depois disso o Claude busca e lê o seu Acervo sem jogar as páginas inteiras na conversa, e você gasta bem menos do seu limite de uso.

Adapte os comandos ao sistema do aluno (Windows ou Mac). Mande o passo a passo inteiro de uma vez e fique disponível para ajudar com o erro de qualquer passo.

---

## Passo 0. Conferir o Python

No terminal:

- Windows: `python --version`
- Mac/Linux: `python3 --version`

Precisa mostrar 3.9 ou mais. Se não tiver Python, baixe em python.org/downloads. No Windows, marque a caixa **Add python.exe to PATH** na primeira tela do instalador. Depois feche e abra o terminal de novo.

## Passo 1. Criar a integração

1. Abra **notion.so/profile/integrations** (no Notion: seu perfil, Conexões, "Desenvolver ou gerenciar integrações").
2. Clique em **Nova integração**.
3. Tipo: **Interna**. Nome: o que quiser (ex.: "Claude").
4. Escolha o workspace onde está o seu Acervo e salve.
5. Na tela da integração, copie o **token** (começa com `ntn_` ou `secret_`). Fica em "Segredos" ou "Token de integração interna".

Os nomes dos botões mudam um pouco entre versões do Notion. O que importa é o tipo **Interna** e o token no final.

> O token é como uma senha do seu Notion. **Não cole no chat com o Claude**, não mande para ninguém, não salve em arquivo que vá para o GitHub. Se vazar, volte nessa tela e gere um novo: o antigo para de valer na hora.

## Passo 2. Conectar a integração às suas páginas

A integração só enxerga o que você compartilhar com ela.

1. No Notion, abra a página principal do seu workspace (a que contém o **Acervo**).
2. Clique em **`···`** (canto superior direito), depois em **Conexões**, e adicione a integração que você criou.

Vale para essa página e para tudo que está dentro dela.

## Passo 3. Guardar o token no computador

Troque `COLE_O_TOKEN_AQUI` pelo seu token. O token vai **só neste comando**, entre aspas. O nome `NOTION_API_TOKEN` não muda.

**Windows (PowerShell):**

```powershell
setx NOTION_API_TOKEN "COLE_O_TOKEN_AQUI"
```

**Mac (Terminal):**

```bash
echo 'export NOTION_API_TOKEN="COLE_O_TOKEN_AQUI"' >> ~/.zshrc
```

Cole um comando de cada vez e dê Enter.

## Passo 4. Reabrir o programa

Feche e abra de novo o VS Code, o Claude Code ou o terminal. A variável só vale em janelas novas.

## Passo 5. Testar

Peça ao Claude para rodar o teste, ou rode você mesmo (caminho da pasta da skill no lugar de `S`):

```
python "S/scripts/notion.py" teste
```

Deu certo quando aparecer algo assim:

```
ok: integracao "Claude" | enxerga 40+ item(ns)
```

## Se der erro

| Mensagem | O que significa | O que fazer |
|---|---|---|
| `NOTION_API_TOKEN nao definida` | O programa não leu a variável | Refaça o Passo 3 e o Passo 4 (feche tudo e abra de novo) |
| `401` ou `unauthorized` | Token errado ou incompleto | Copie o token de novo, sem espaço sobrando, e refaça o Passo 3 |
| `enxerga 0 item(ns)` | Token certo, mas nenhuma página conectada | Refaça o Passo 2 na página principal |
| `object_not_found` ao ler uma página | Essa página está fora da conexão | Conecte a integração nela (Passo 2) |
| `KeyError` com um texto grande | O token foi colado no lugar do nome da variável | O nome é sempre `NOTION_API_TOKEN`; o token vai só dentro das aspas do `setx` |
| `python` não é reconhecido | Python não instalado ou fora do PATH | Passo 0 (Mac: use `python3`) |

## Opcional: onde guardar os arquivos lidos

O script salva as páginas lidas em arquivos `.md`. Por padrão vão para uma pasta `notion-saida` dentro da pasta onde você estiver. Para fixar um lugar, defina a variável `NOTION_SAIDA` do mesmo jeito do Passo 3, apontando para a pasta que preferir.
