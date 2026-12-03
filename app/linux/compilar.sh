#!/bin/bash
# compilar.sh - gera o programa "quiz-biblico" (Quiz Bíblico para Linux) em app/linux/build/
# Precisa (uma vez):  sudo apt install -y build-essential pkg-config libwebkit2gtk-4.1-dev
# Estrutura copiada do Aplicativo Linux da Bíblia ARC-1911 (GTK + WebKitGTK), sem kernel.
set -e
cd "$(dirname "$0")"
mkdir -p build
gcc -O2 -Wall -Wextra -c src/app_linux.c -o build/app.o $(pkg-config --cflags gtk+-3.0 webkit2gtk-4.1)
gcc -o build/quiz-biblico build/app.o $(pkg-config --libs gtk+-3.0 webkit2gtk-4.1)
echo "Pronto: $(pwd)/build/quiz-biblico"
