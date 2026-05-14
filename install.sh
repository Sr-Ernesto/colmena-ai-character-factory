#!/bin/bash
set -e
SKILL_DIR="$HOME/.hermes/skills/colmena/colmena-ai-character-factory"
echo "🎭 Instalando Colmena AI Character Factory v1.0.0..."
if [ -d "$SKILL_DIR" ]; then
    echo "✅ Ya instalada. Actualizar: cd $SKILL_DIR && git pull"
else
    mkdir -p "$HOME/.hermes/skills/colmena/"
    cd "$HOME/.hermes/skills/colmena/"
    git clone https://github.com/Sr-Ernesto/colmena-ai-character-factory.git
    echo "✅ Instalada en $SKILL_DIR"
fi
