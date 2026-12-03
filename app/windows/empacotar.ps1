# empacotar.ps1 - gera teste-desktop\QuizBiblico-Windows-teste.zip (pasta QuizBiblico com
# QuizBiblico.exe, WebView2Loader.dll, ui\ e LEIA-ME.txt). A pasta ui\ é copiada de app\ui
# a cada vez (não duplique à mão). Rode antes o compilar.ps1.
# Uso: powershell -ExecutionPolicy Bypass -File app\windows\empacotar.ps1 [nome-do-zip]

param([string]$Nome = "QuizBiblico-Windows-teste.zip")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$raiz  = (Resolve-Path "..\..").Path
$pasta = "build\pacote\QuizBiblico"
$saida = Join-Path $raiz "teste-desktop"
$zip   = Join-Path $saida $Nome

Remove-Item -Recurse -Force "build\pacote" -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force $pasta, $saida | Out-Null
Copy-Item "build\QuizBiblico.exe", "kit\WebView2Loader.dll" $pasta
Copy-Item "..\ui" $pasta -Recurse

$leia = @"
Quiz Bíblico - Passatempo Bíblico - Aplicativo para Windows

Para abrir: dê dois cliques em QuizBiblico.exe.
Não precisa instalar e funciona sem internet.
Para levar no pendrive: copie esta pasta inteira.

Se aparecer 'O Windows protegeu o computador':
clique em 'Mais informações' e depois em 'Executar assim mesmo'.

Base: Bíblia Almeida ARC-1911 · Ver. 11/26
Projeto aberto: https://github.com/RomuloCSR/quiz-biblico-arc1911
Doação espontânea para a obra via PIX: 21980934118
"@
[IO.File]::WriteAllText((Join-Path (Resolve-Path $pasta) "LEIA-ME.txt"), $leia, (New-Object Text.UTF8Encoding($true)))

Remove-Item $zip -ErrorAction SilentlyContinue
Compress-Archive -Path $pasta -DestinationPath $zip
Write-Host "Pronto: $zip ($([math]::Round((Get-Item $zip).Length/1MB,2)) MB)"
(Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
