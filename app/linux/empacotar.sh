#!/bin/bash
# empacotar.sh - gera teste-desktop/QuizBiblico-Linux-teste.tar.gz (pasta QuizBiblico com o
# programa quiz-biblico, ui/, ícone, instalar-menu.sh, desinstalar.sh e LEIA-ME.txt).
# A pasta ui/ é copiada de app/ui a cada vez (não duplique à mão).
# Uso (WSL):  bash app/linux/empacotar.sh [nome.tar.gz]
set -e
cd "$(dirname "$0")"
NOME="${1:-QuizBiblico-Linux-teste.tar.gz}"
SAIDA="$(cd ../.. && pwd)/teste-desktop"
mkdir -p "$SAIDA"

# Compila numa pasta do Linux (no disco do Windows as permissões não funcionam)
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp -r src compilar.sh "$TMP/"
bash "$TMP/compilar.sh"

P="$TMP/pacote/QuizBiblico"
mkdir -p "$P"
cp "$TMP/build/quiz-biblico" "$P/"
cp -r ../ui "$P/"
cp quiz-biblico.png instalar-menu.sh desinstalar.sh "$P/"
sed -i 's/\r$//' "$P/instalar-menu.sh" "$P/desinstalar.sh"

cat > "$P/LEIA-ME.txt" <<'EOF'
Quiz Bíblico - Passatempo Bíblico - Aplicativo para Linux

PARA ABRIR
Dê dois cliques em "quiz-biblico" (se perguntar, escolha "Executar").
Ou, no Terminal, dentro desta pasta:  ./quiz-biblico
Não precisa de internet.

PARA COLOCAR NO MENU DE APLICATIVOS (sem senha)
Clique com o botão direito em "instalar-menu.sh" e escolha "Executar como programa".
Ou, no Terminal, dentro desta pasta:  ./instalar-menu.sh
Depois procure "Quiz Bíblico" no menu.

PARA REMOVER DO MENU E DO COMPUTADOR
No Terminal:  ~/.local/share/quiz-biblico-app/desinstalar.sh

SE NÃO ABRIR
Instale a peça que falta (uma vez só):
  sudo apt install -y libwebkit2gtk-4.1-0
Se disser que o arquivo não é executável, no Terminal, dentro desta pasta:
  chmod +x quiz-biblico instalar-menu.sh desinstalar.sh

PRECISA DE
Ubuntu 24.04 ou mais novo, ou outro Linux equivalente.

Base: Bíblia Almeida ARC-1911 · Ver. 11/26
Projeto aberto: https://github.com/RomuloCSR/quiz-biblico-arc1911
Gratuito, sem anúncios e sem coleta de dados.
Doação espontânea para a obra via PIX: 21980934118
EOF

find "$P" -type d -exec chmod 0755 {} +
find "$P" -type f -exec chmod 0644 {} +
chmod 0755 "$P/quiz-biblico" "$P/instalar-menu.sh" "$P/desinstalar.sh"

rm -f "$SAIDA/$NOME"
tar --sort=name --owner=0 --group=0 --numeric-owner -czf "$SAIDA/$NOME" -C "$TMP/pacote" QuizBiblico
ls -l "$SAIDA/$NOME"
sha256sum "$SAIDA/$NOME"
