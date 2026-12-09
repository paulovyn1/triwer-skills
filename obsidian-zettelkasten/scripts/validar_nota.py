#!/usr/bin/env python3
"""Valida notas do vault do aluno em disco, sem gastar tokens do modelo.

Uso:
  python validar_nota.py --ancoras              # lista as Âncoras lendo a pasta
  python validar_nota.py "<nota.md>" ["<outra.md>" ...]

O vault vem de memoria.md (linhas `vault:` e `ancoras:`, gravadas no primeiro uso).
Sobrescrever: --vault "<pasta>" --pasta-ancoras "<subpasta>" ou a variável VAULT_ZK.

Confere: frontmatter, tags em lista, date e type, related (1 wikilink, entre
aspas), wikilinks sem nota, Âncora linkada, 2 links de saída, seção Conexões e
link de entrada (esses quatro só para type permanent).
Saída: uma linha por problema. Código de saída 1 se houver ERRO.
"""
import os
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
WIKI = re.compile(r"(?<!!)\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
EMBED = re.compile(r"!\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")


def ler_memoria():
    cfg = {}
    arq = SKILL_DIR / "memoria.md"
    if arq.is_file():
        for linha in arq.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\s*-?\s*([a-z_]+):\s*(.+?)\s*$", linha)
            if m:
                cfg[m.group(1)] = m.group(2).strip("`\"' ")
    return cfg


def split_front(text):
    if not text.startswith("---"):
        return None, text
    m = re.match(r"---\s*\n(.*?)\n---\s*\n?(.*)", text, re.S)
    if not m:
        return None, text
    return m.group(1), m.group(2)


def arquivos_md(vault):
    for p in vault.rglob("*.md"):
        if ".obsidian" not in p.parts:
            yield p


def build_index(vault):
    """nome/alias (minúsculo) -> caminho. Inclui arquivos não-md (imagens)."""
    idx = {}
    for p in vault.rglob("*"):
        if p.is_file() and ".obsidian" not in p.parts:
            idx.setdefault(p.name.lower(), p)
            if p.suffix == ".md":
                idx.setdefault(p.stem.lower(), p)
    for p in arquivos_md(vault):
        try:
            head = p.read_text(encoding="utf-8", errors="ignore")[:1500]
        except OSError:
            continue
        fm, _ = split_front(head if head.endswith("\n") else head + "\n")
        if not fm:
            continue
        bloco = "\n".join(re.findall(r"aliases:\s*\n((?:\s+-.*\n?)+)", fm))
        for a in re.findall(r"^\s*-\s*\"?([^\"\n]+?)\"?\s*$", bloco, re.M):
            idx.setdefault(a.strip().lower(), p)
    return idx


def tem_entrada(vault, stem, alvo):
    pat = re.compile(r"\[\[" + re.escape(stem) + r"(?:[#\|][^\]]*)?\]\]", re.I)
    for p in arquivos_md(vault):
        if p == alvo:
            continue
        try:
            if pat.search(p.read_text(encoding="utf-8", errors="ignore")):
                return True
        except OSError:
            continue
    return False


def validar(path, vault, ancoras_dir, idx, ancoras):
    erros, avisos = [], []
    text = path.read_text(encoding="utf-8")
    fm, corpo = split_front(text)
    if fm is None:
        return ["ERRO sem frontmatter"], avisos

    if re.search(r"^tags:\s*\[", fm, re.M):
        erros.append("ERRO tags inline [a, b]: usar lista com traços")
    elif not re.search(r"^tags:\s*\n\s+-", fm, re.M):
        erros.append("ERRO tags ausente ou fora de lista")
    if not re.search(r"^(date|Data):\s*\S", fm, re.M):
        erros.append("ERRO date ausente")
    tipo = re.search(r"^(type|Tipo):\s*(\S+)", fm, re.M)
    if not tipo:
        if ancoras_dir in path.parents:
            avisos.append("AVISO Âncora sem type: acrescentar type: anchor")
        else:
            erros.append("ERRO type ausente")
    tipo = tipo.group(2).strip("\"'") if tipo else ""

    rel = re.search(r"^related:\s*(.*)$", fm, re.M)
    if rel:
        v = rel.group(1).strip()
        n = len(re.findall(r"\[\[", v))
        if n > 1:
            erros.append("ERRO related com mais de 1 wikilink")
        elif n == 1 and not re.fullmatch(r"\"\[\[.+\]\]\"", v):
            erros.append("ERRO related sem aspas duplas em volta do wikilink")
        elif v in ('"[[]]"', ""):
            avisos.append("AVISO related vazio: remover o campo ou preencher")

    links = [l.strip() for l in WIKI.findall(text)]
    for l in sorted(set(links)):
        if l and l.lower() not in idx:
            erros.append(f"ERRO wikilink sem nota: [[{l}]]")
    for l in sorted(set(x.strip() for x in EMBED.findall(text))):
        if l.lower() not in idx:
            erros.append(f"ERRO embed sem arquivo: ![[{l}]]")

    if tipo == "permanent":
        saida = {l.lower() for l in links if l.lower() != path.stem.lower()}
        if len(saida) < 2:
            erros.append("ERRO permanent com menos de 2 links de saída")
        if not (saida & ancoras):
            erros.append("ERRO permanent sem Âncora linkada")
        if not re.search(r"^## Conexões", corpo, re.M):
            erros.append("ERRO permanent sem seção ## Conexões")
        if not tem_entrada(vault, path.stem, path):
            avisos.append("AVISO nenhum link de entrada: linkar de uma Âncora ou nota do tema")
    return erros, avisos


def pegar_opcao(args, nome):
    if nome in args:
        i = args.index(nome)
        valor = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
        return valor
    return None


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = ler_memoria()
    vault_arg = pegar_opcao(args, "--vault")
    anc_arg = pegar_opcao(args, "--pasta-ancoras")
    vault = vault_arg or os.environ.get("VAULT_ZK") or cfg.get("vault")
    if not vault or not Path(vault).is_dir():
        print("ERRO vault não configurado: rode o Passo 0 da skill (grava vault em memoria.md)")
        return 2
    vault = Path(vault)
    ancoras_dir = vault / (anc_arg or cfg.get("ancoras") or "Âncoras")
    nomes = sorted(p.stem for p in ancoras_dir.glob("*.md")) if ancoras_dir.is_dir() else []

    if args and args[0] == "--ancoras":
        if not ancoras_dir.is_dir():
            print(f"ERRO pasta de Âncoras não existe: {ancoras_dir}")
            return 2
        print("\n".join(nomes))
        return 0
    if not args:
        print(__doc__)
        return 2

    idx = build_index(vault)
    ancoras = {n.lower() for n in nomes}
    falhou = False
    for a in args:
        p = Path(a)
        if not p.is_file():
            print(f"{a}: ERRO arquivo não encontrado")
            falhou = True
            continue
        erros, avisos = validar(p, vault, ancoras_dir, idx, ancoras)
        if not erros and not avisos:
            print(f"{p.name}: OK")
        for e in erros + avisos:
            print(f"{p.name}: {e}")
        falhou = falhou or bool(erros)
    return 1 if falhou else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
