#!/bin/bash
# Teste no WSLg: extrai o pacote, abre o quiz-biblico, salva o print da tela e fecha sozinho.
# Uso (PowerShell): wsl -e bash /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app/linux/testar-wslg.sh
set -e
RAIZ=/mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911
T="$HOME/kc-quiz-linux-teste"
rm -rf "$T"; mkdir -p "$T"
tar -xzf "$RAIZ/teste-desktop/QuizBiblico-Linux-teste.tar.gz" -C "$T"
cd "$T/QuizBiblico"
ls -l
export DISPLAY="${DISPLAY:-:0}" WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-wayland-0}" XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/mnt/wslg/runtime-dir}"
echo "== ldd (faltando):"; ldd ./quiz-biblico | grep "not found" || echo "nada faltando"
QUIZ_CAPTURA="$RAIZ/teste-desktop/print-linux-inicio.png" timeout 40 ./quiz-biblico 2>/dev/null || true
QUIZ_CAPTURA="$RAIZ/teste-desktop/print-linux-livro.png" timeout 40 ./quiz-biblico '#quiz/livro-40' 2>/dev/null || true
echo "== localStorage guardado em ~/.local/share/quiz-biblico:"
find "$HOME/.local/share/quiz-biblico" -type f | head -5
