#!/bin/bash
# =============================================================================
# instalar-menu.sh - coloca o Quiz Bíblico no menu de aplicativos
# Como usar: clique com o botão direito neste arquivo e escolha
# "Executar como programa". Ou, no Terminal, dentro desta pasta: ./instalar-menu.sh
# Não pede senha (sem sudo). Pode rodar de novo quantas vezes quiser.
# Só mexe em ~/.local/share/quiz-biblico-app e no atalho
# ~/.local/share/applications/quiz-biblico.desktop.
# O progresso do quiz fica em ~/.local/share/quiz-biblico (não é apagado aqui).
# (Copiado do instalar-menu.sh do Aplicativo Linux da Bíblia ARC-1911.)
# =============================================================================
set -e

TITULO="Quiz Bíblico"
LOG="${HOME:-/tmp}/quiz-biblico-instalacao.log"
avisar() {
    if [ "$1" = erro ]; then echo "$2" >&2; else echo "$2"; fi
    if [ -t 0 ] || [ -t 1 ]; then return 0; fi
    if [ -n "$DISPLAY$WAYLAND_DISPLAY" ] && command -v zenity >/dev/null 2>&1; then
        if [ "$1" = erro ]; then
            zenity --error --title="$TITULO" --no-wrap --text="$2" >/dev/null 2>&1 && return 0
        else
            zenity --info --title="$TITULO" --no-wrap --text="$2" >/dev/null 2>&1 && return 0
        fi
    fi
    if [ -n "$DISPLAY$WAYLAND_DISPLAY" ] && command -v notify-send >/dev/null 2>&1; then
        notify-send --app-name="$TITULO" "$TITULO" "$2" >/dev/null 2>&1 && return 0
    fi
    { echo "== $(date '+%d/%m/%Y %H:%M:%S') instalar-menu.sh ($1)"; echo "$2"; echo; } >> "$LOG" 2>/dev/null || true
}
trap 'avisar erro "Erro: a instalação não terminou. Abra o Terminal nesta pasta e rode ./instalar-menu.sh para ver o motivo."' ERR

cd "$(dirname "$(readlink -f "$0")")"
ORIGEM="$(pwd)"
if [ -z "$HOME" ] || [ ! -d "$HOME" ]; then
    trap - ERR; avisar erro "Erro: pasta pessoal (HOME) não encontrada."; exit 1
fi
if [ ! -f "$ORIGEM/quiz-biblico" ] || [ ! -f "$ORIGEM/ui/index.html" ]; then
    trap - ERR; avisar erro "Erro: rode este arquivo de dentro da pasta QuizBiblico (a que veio no download)."; exit 1
fi

DESTINO="$HOME/.local/share/quiz-biblico-app"
MENU="$HOME/.local/share/applications"
ATALHO="$MENU/quiz-biblico.desktop"

mkdir -p "$DESTINO"
if [ "$ORIGEM" != "$(readlink -f "$DESTINO")" ]; then
    rm -rf "$DESTINO/ui"
    cp -f "$ORIGEM/quiz-biblico" "$ORIGEM/quiz-biblico.png" "$DESTINO/"
    cp -r "$ORIGEM/ui" "$DESTINO/"
    for f in LEIA-ME.txt instalar-menu.sh desinstalar.sh; do
        if [ -f "$ORIGEM/$f" ]; then cp -f "$ORIGEM/$f" "$DESTINO/"; fi
    done
fi
find "$DESTINO" -type d -exec chmod 755 {} +
find "$DESTINO" -type f -exec chmod 644 {} +
chmod 755 "$DESTINO/quiz-biblico"
for f in instalar-menu.sh desinstalar.sh; do
    if [ -f "$DESTINO/$f" ]; then chmod 755 "$DESTINO/$f"; fi
done

# StartupWMClass igual ao id do GtkApplication em src/app_linux.c (com.romulocsr.quizbiblico)
mkdir -p "$MENU"
cat > "$ATALHO" <<EOF
[Desktop Entry]
Type=Application
Version=1.5
Name=Quiz Bíblico
GenericName=Passatempo Bíblico
Comment=Sabedoria e Conhecimento: perguntas dos 66 livros da Bíblia
Exec="$DESTINO/quiz-biblico"
Path=$DESTINO
Icon=$DESTINO/quiz-biblico.png
Terminal=false
Categories=Education;Game;
Keywords=Quiz;Bíblia;Biblia;Perguntas;Almeida;
StartupNotify=true
StartupWMClass=com.romulocsr.quizbiblico
EOF
chmod 644 "$ATALHO"

FALTA=""
if command -v ldd >/dev/null 2>&1 && ldd "$DESTINO/quiz-biblico" 2>/dev/null | grep -q "not found"; then
    FALTA="

Falta uma peça no sistema. Abra o Terminal e rode (uma vez só; pede a senha do computador):
  sudo apt install -y libwebkit2gtk-4.1-0"
fi

trap - ERR
avisar info "Pronto! Procure \"Quiz Bíblico\" no menu de aplicativos.
Instalado em: $DESTINO
Para remover: rode $DESTINO/desinstalar.sh$FALTA"
if [ -t 0 ] && [ -z "$QUIZ_SEM_PAUSA" ]; then
    read -r -p "Aperte ENTER para fechar..." _ || true
fi
