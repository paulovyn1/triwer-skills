#!/bin/bash

# =============================================================
# Triwer Skills — Instalador do obsidian-zettelkasten (Mac e Linux)
# =============================================================

set -e

REPO="https://raw.githubusercontent.com/paulovyn1/triwer-skills/main/obsidian-zettelkasten"
SKILLS_DIR="$HOME/.claude/skills"
SKILL_DIR="$SKILLS_DIR/obsidian-zettelkasten"
VERSION_URL="$REPO/VERSION"
VERSION_FILE="$SKILL_DIR/VERSION"

# Cores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}╔══════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Triwer Skills — obsidian-zettelkasten      ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════╝${NC}"
echo ""

# Verificar curl
if ! command -v curl &> /dev/null; then
    echo -e "${RED}✗ curl não encontrado. Instale o curl e tente novamente.${NC}"
    exit 1
fi

# Buscar versão disponível no repositório
echo -e "${YELLOW}→ Verificando versão disponível...${NC}"
REMOTE_VERSION=$(curl -fsSL "$VERSION_URL" 2>/dev/null || echo "")

if [ -z "$REMOTE_VERSION" ]; then
    echo -e "${RED}✗ Não foi possível conectar ao repositório. Verifique sua conexão.${NC}"
    exit 1
fi

echo -e "   Versão disponível: ${GREEN}$REMOTE_VERSION${NC}"

# Verificar versão instalada
INSTALLED_VERSION=""
if [ -f "$VERSION_FILE" ]; then
    INSTALLED_VERSION=$(cat "$VERSION_FILE")
fi

if [ "$INSTALLED_VERSION" = "$REMOTE_VERSION" ]; then
    echo ""
    echo -e "${GREEN}✓ Você já tem a versão mais recente instalada ($INSTALLED_VERSION).${NC}"
    echo ""
    exit 0
fi

if [ -n "$INSTALLED_VERSION" ]; then
    echo -e "   Versão instalada:  ${YELLOW}$INSTALLED_VERSION${NC}"
    echo -e "${YELLOW}→ Atualizando para $REMOTE_VERSION...${NC}"
    UPDATE=true
else
    echo -e "   Nenhuma versão instalada."
    echo -e "${YELLOW}→ Instalando versão $REMOTE_VERSION...${NC}"
    UPDATE=false
fi

echo ""

# Função para baixar arquivo
download_file() {
    local remote_path="$1"
    local local_path="$2"
    local dir=$(dirname "$local_path")
    mkdir -p "$dir"
    curl -fsSL "$REPO/$remote_path" -o "$local_path"
}

# Criar estrutura de pastas
echo -e "${YELLOW}→ Criando pastas...${NC}"
mkdir -p "$SKILL_DIR/references" "$SKILL_DIR/scripts"

# Baixar arquivos
echo -e "${YELLOW}→ Baixando obsidian-zettelkasten...${NC}"
download_file "SKILL.md" "$SKILL_DIR/SKILL.md"
download_file "CHANGELOG.md" "$SKILL_DIR/CHANGELOG.md"
for f in templates.md conexoes.md indices.md sintaxe-avancada.md; do
    download_file "references/$f" "$SKILL_DIR/references/$f"
done
for f in achar_vault.py validar_nota.py; do
    download_file "scripts/$f" "$SKILL_DIR/scripts/$f"
done
# arquivos da v2 que não existem mais
rm -f "$SKILL_DIR/references/connection-patterns.md" "$SKILL_DIR/references/estrutura-recomendada.md"

# memoria.md: nunca sobrescrever (dados pessoais do usuário)
if [ -f "$SKILL_DIR/memoria.md" ]; then
    echo -e "   ↳ memoria.md mantido (o caminho do seu vault continua salvo)"
else
    echo -e "   ↳ memoria.md será criado no primeiro uso (guarda onde fica o seu vault)"
fi

# Salvar versão instalada
echo "$REMOTE_VERSION" > "$VERSION_FILE"

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════╗${NC}"
if [ "$UPDATE" = true ]; then
    echo -e "${GREEN}║   ✓ Atualização concluída!                   ║${NC}"
else
    echo -e "${GREEN}║   ✓ Instalação concluída!                    ║${NC}"
fi
echo -e "${GREEN}║   Versão: $REMOTE_VERSION$(printf '%*s' $((35 - ${#REMOTE_VERSION})) '')║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════╝${NC}"
echo ""
echo -e "  ${BLUE}Próximos passos:${NC}"
echo -e "  1. Não precisa rodar por comando: sempre que você pedir para salvar"
echo -e "     algo no Obsidian, esta skill entra em ação"
echo ""
echo -e "  2. No primeiro uso ela descobre onde fica o seu vault e pergunta"
echo -e "     se está certo (leva alguns segundos, só uma vez)"
echo ""
echo -e "  3. Opcional: ter o Python 3 instalado, para a skill validar cada nota"
echo ""
