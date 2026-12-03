#!/bin/bash
# =============================================================================
# desinstalar.sh - tira o Quiz Bíblico do menu e do computador
# Como usar: clique com o botão direito e escolha "Executar como programa".
# Ou, no Terminal:  ~/.local/share/quiz-biblico-app/desinstalar.sh
# Não pede senha (sem sudo). Não mexe na pasta que você baixou.
# Apaga ~/.local/share/quiz-biblico-app, o atalho
# ~/.local/share/applications/quiz-biblico.desktop e o progresso
# ~/.local/share/quiz-biblico (e o cache ~/.cache/quiz-biblico).
# (Copiado do desinstalar.sh do Aplicativo Linux da Bíblia ARC-1911.)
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
    { echo "== $(date '+%d/%m/%Y %H:%M:%S') desinstalar.sh ($1)"; echo "$2"; echo; } >> "$LOG" 2>/dev/null || true
}
trap 'avisar erro "Erro: a remoção não terminou. No Terminal, rode ~/.local/share/quiz-biblico-app/desinstalar.sh para ver o motivo."' ERR

if [ -z "$HOME" ] || [ ! -d "$HOME" ]; then
    trap - ERR; avisar erro "Erro: pasta pessoal (HOME) não encontrada."; exit 1
fi
DESTINO="$HOME/.local/share/quiz-biblico-app"
DADOS="$HOME/.local/share/quiz-biblico"
CACHE="$HOME/.cache/quiz-biblico"
ATALHO="$HOME/.local/share/applications/quiz-biblico.desktop"

rm -f "$ATALHO"
for p in "$DESTINO" "$DADOS" "$CACHE"; do
    case "$p" in
        */.local/share/quiz-biblico-app|*/.local/share/quiz-biblico|*/.cache/quiz-biblico) rm -rf "$p" ;;
        *) trap - ERR; avisar erro "Erro: pasta inesperada, nada foi apagado."; exit 1 ;;
    esac
done

trap - ERR
avisar info "Pronto! O Quiz Bíblico foi removido do menu e do computador.
A pasta que você baixou (QuizBiblico) não foi apagada."
if [ -t 0 ] && [ -z "$QUIZ_SEM_PAUSA" ]; then
    read -r -p "Aperte ENTER para fechar..." _ || true
fi
