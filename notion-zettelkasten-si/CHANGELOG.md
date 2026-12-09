# Changelog — notion-zettelkasten-si

Este arquivo é lido automaticamente pela própria skill (verificação de
versão no BOOT, em `SKILL.md`) para avisar o aluno quando há uma versão mais
nova disponível. Formato de cada entrada, sempre com a mais recente no topo:

```
## <versão> [CRITICAL] - <data>
- resumo objetivo da mudança
```

A tag `[CRITICAL]` (opcional) é o que faz a skill **bloquear** o uso até o
aluno atualizar, em vez de só avisar. Só use em correções que mudam o
resultado entregue ao aluno — não em ajustes cosméticos.

Histórico anterior à v1.1.1 está condensado no campo `metadata` do
frontmatter do `SKILL.md` (não duplicado aqui).

---

## 1.2.0 - 2026-12-09
- Modo script opcional: scripts/notion.py (busca e leitura do Notion pela API, só biblioteca padrão do Python), references/comandos-notion-py.md e references/conectar-api-notion.md (passo a passo que a skill só envia se o aluno aceitar ativar). A skill pergunta uma vez por conversa se o aluno quer ativar. Criar e editar páginas continua pelo MCP.

## 1.1.1 - 2026-07-10
- Adiciona verificação automática de versão no BOOT: a skill agora compara
  sua própria versão com a mais recente publicada neste arquivo e avisa o
  aluno quando há atualização disponível (ou bloqueia, se marcada como
  `[CRITICAL]`).
