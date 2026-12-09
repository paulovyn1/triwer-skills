#!/usr/bin/env python3
"""Lista os vaults do Obsidian instalados neste computador (só leitura).

Uso: python achar_vault.py
Lê o arquivo obsidian.json que o próprio Obsidian mantém e imprime um vault
por linha: caminho | ultima atividade. O mais recente vem primeiro.
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def candidatos():
    home = Path.home()
    if sys.platform.startswith("win"):
        base = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
        yield base / "obsidian" / "obsidian.json"
    elif sys.platform == "darwin":
        yield home / "Library" / "Application Support" / "obsidian" / "obsidian.json"
    else:
        yield home / ".config" / "obsidian" / "obsidian.json"
        yield home / ".var" / "app" / "md.obsidian.Obsidian" / "config" / "obsidian" / "obsidian.json"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for arq in candidatos():
        if not arq.is_file():
            continue
        try:
            vaults = json.loads(arq.read_text(encoding="utf-8")).get("vaults", {})
        except (OSError, ValueError):
            continue
        itens = sorted(vaults.values(), key=lambda v: v.get("ts", 0), reverse=True)
        for v in itens:
            caminho = v.get("path", "")
            if not caminho or not Path(caminho).is_dir():
                continue
            ts = v.get("ts")
            quando = datetime.fromtimestamp(ts / 1000).strftime("%Y-%m-%d") if ts else "?"
            print(f"{caminho} | {quando}")
        return 0
    print("NENHUM vault encontrado: pergunte ao aluno o caminho da pasta do vault.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
