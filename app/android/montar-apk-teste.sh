#!/bin/bash
# Quiz Bíblico ARC-1911: monta o APK de TESTE no WSL Ubuntu, numa cópia em ~/kc-quiz-apk
# (o build fica fora da pasta do Windows). Chave debug padrão do Android SDK.
# Uso (PowerShell):  wsl -e bash /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app/android/montar-apk-teste.sh
set -euo pipefail
ORIGEM=/mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app
COPIA="$HOME/kc-quiz-apk"
SAIDA=/mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/teste-celular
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
cp "$APK" "$SAIDA/QuizBiblico-teste-0.2.apk"
BT="$SDK/build-tools/34.0.0"
echo "== apksigner verify"
"$BT/apksigner" verify --print-certs "$SAIDA/QuizBiblico-teste-0.2.apk" | head -4
echo "== aapt badging"
"$BT/aapt" dump badging "$SAIDA/QuizBiblico-teste-0.2.apk" | grep -E "^(package|application-label|sdkVersion|targetSdkVersion|uses-permission)" || true
echo "== permissoes"
"$BT/aapt" dump permissions "$SAIDA/QuizBiblico-teste-0.2.apk"
echo "== assets do quiz"
unzip -l "$SAIDA/QuizBiblico-teste-0.2.apk" | grep 'assets/ui/' | awk '{print $4}'
echo "== sha256"
sha256sum "$SAIDA/QuizBiblico-teste-0.2.apk"
ls -l "$SAIDA/QuizBiblico-teste-0.2.apk"
