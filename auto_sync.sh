#!/bin/bash
# Auto-sync: detecta alterações e faz commit+push automaticamente

PROJECT_DIR="/Users/renatanunes/Downloads/Projeto Claude Code"
IGNORE_PATTERN="(__pycache__|\.pyc|\.DS_Store|\.log)"

echo "Monitorando alterações em: $PROJECT_DIR"
echo "Pressione Ctrl+C para parar."

fswatch -o -r --exclude "$IGNORE_PATTERN" "$PROJECT_DIR" | while read -r count; do
  cd "$PROJECT_DIR" || exit

  # Verifica se há alterações reais
  if git diff --quiet && git diff --cached --quiet && [ -z "$(git ls-files --others --exclude-standard)" ]; then
    continue
  fi

  TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
  echo "[$TIMESTAMP] Alteração detectada — commitando e enviando..."

  git add -A
  git commit -m "Auto-sync: $TIMESTAMP"
  git push origin master

  echo "[$TIMESTAMP] Enviado para o GitHub."
done
