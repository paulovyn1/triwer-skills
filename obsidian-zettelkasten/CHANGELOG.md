# Changelog — obsidian-zettelkasten

Este arquivo é lido automaticamente pela própria skill (verificação de
versão no BOOT, em `SKILL.md`) para avisar o aluno quando há uma versão mais
nova disponível. Formato de cada entrada, sempre com a mais recente no topo:

```
## <versão> [CRITICAL] - <data>
- resumo objetivo da mudança
```

A tag `[CRITICAL]` (opcional) é o que faz a skill **bloquear** o uso até o
aluno atualizar, em vez de só avisar. Só use em correções que mudam o
resultado entregue ao aluno, não em ajustes cosméticos.

---

## 3.0.0 - 2026-12-09
- Reescrita da v2.0.0. O primeiro uso agora descobre onde fica o seu vault (scripts/achar_vault.py), confirma com você, cria só as pastas que faltarem (com o seu ok) e guarda os caminhos em memoria.md, que nenhuma atualização sobrescreve. Quem já usava a v2.0.0 mantém o memoria.md: a skill só acrescenta as linhas novas. A skill agora mora no repositório triwer-skills, com as outras: quem instalou a v2.0.0 atualiza rodando o comando novo do card da Fábrica (o repositório antigo deixou de receber atualizações).
- As Âncoras são lidas direto da pasta do vault. A v2 guardava uma lista no memoria.md, que ficava desatualizada a cada Âncora nova.
- Funciona sem o conector MCP do Obsidian: grava direto na pasta do vault. Com o conector, confere se ele aponta para o mesmo vault.
- Validação em disco antes de entregar a nota (scripts/validar_nota.py): frontmatter, related, wikilinks quebrados, Âncora, 2 links de saída, Conexões e link de entrada.
- Checagem de duplicata pelo índice ou Âncora do tema, antes de busca solta.
- Aviso de que gravar por cima sobrescreve a nota inteira; "reescrever" cria nova nota com sufixo de versão.
- Verificação de versão no início, com aviso de atualização.
- Removidos references/connection-patterns.md e references/estrutura-recomendada.md (o instalador apaga os dois). A estrutura de pastas sugerida para vault novo agora está no próprio SKILL.md.
