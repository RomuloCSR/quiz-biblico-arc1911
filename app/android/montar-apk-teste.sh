#!/bin/bash
# Quiz Bíblico ARC-1911: monta o APK no WSL Ubuntu, numa cópia em ~/kc-quiz-apk
# (o build fica fora da pasta do Windows). Chave debug padrão do Android SDK, a mesma
# de todas as versões (assim cada versão instala por cima da anterior).
# A versão (versionName/versionCode) fica em app/build.gradle.kts.
# Uso (PowerShell):
#   teste:   wsl -e bash /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app/android/montar-apk-teste.sh
#   público: wsl -e bash /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app/android/montar-apk-teste.sh releases-1.0 QuizBiblico.apk
set -euo pipefail
RAIZ=/mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911
ORIGEM="$RAIZ/app"
COPIA="$HOME/kc-quiz-apk"
SAIDA="$RAIZ/${1:-teste-celular}"
NOME="${2:-QuizBiblico-teste-0.3.apk}"
SDK="$HOME/android-sdk"

mkdir -p "$COPIA" "$SAIDA"
rsync -a --delete --exclude 'build/' --exclude '.gradle/' --exclude 'local.properties' "$ORIGEM/android/" "$COPIA/android/"
rsync -a --delete "$ORIGEM/ui/" "$COPIA/ui/"
echo "sdk.dir=$SDK" > "$COPIA/android/local.properties"
cd "$COPIA/android"
sed -i 's/\r$//' gradlew
chmod +x gradlew
./gradlew --no-daemon -q assembleDebug

APK="$COPIA/android/app/build/outputs/apk/debug/app-debug.apk"
DEST="$SAIDA/$NOME"
cp "$APK" "$DEST"
BT="$SDK/build-tools/34.0.0"
echo "== apksigner verify"
"$BT/apksigner" verify --print-certs "$DEST" | head -4
"$BT/apksigner" verify "$DEST" && echo "ASSINATURA_OK"
echo "== aapt badging"
"$BT/aapt" dump badging "$DEST" | grep -E "^(package|application-label|application:|sdkVersion|targetSdkVersion|uses-permission)" || true
echo "== permissoes"
"$BT/aapt" dump permissions "$DEST"
echo "== assets do quiz"
unzip -l "$DEST" | grep 'assets/ui/' | awk '{print $4}'
echo "== icone (ic_launcher deve ser 0)"
unzip -l "$DEST" | grep -c 'res/mipmap.*ic_quiz' || true
unzip -l "$DEST" | grep -c ic_launcher || true
echo "== sha256"
sha256sum "$DEST"
ls -l "$DEST"
