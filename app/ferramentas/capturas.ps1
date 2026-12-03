# Quiz Bíblico ARC-1911: capturas da tela com Edge headless (arquivos locais, sem servidor)
# e teste do sorteio. Saída: app\_capturas\  Uso: powershell -File app\ferramentas\capturas.ps1
$app    = Split-Path -Parent $PSScriptRoot
$ui     = Join-Path $app 'ui\index.html'
$out    = Join-Path $app '_capturas'
New-Item -ItemType Directory -Force $out | Out-Null
Get-ChildItem $out -Filter *.png | Remove-Item
$edge   = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$perfil = Join-Path $env:TEMP 'quiz-arc1911-edge-perfil'
$moldura = 'file:///' + ((Join-Path $PSScriptRoot 'moldura-celular.html') -replace '\\', '/')
$base   = 'file:///' + ($ui -replace '\\', '/')

function Capturar($sufixo, $nome, $tamanho, $altura) {
  $url = $base + $sufixo
  if ($tamanho -eq 'celular') { $url = $moldura + '?' + [uri]::EscapeDataString($url); $janela = '412,915' }
  else { $janela = "1360,$altura" }
  $png = Join-Path $out "$nome.png"
  & $edge --headless --disable-gpu --hide-scrollbars --user-data-dir="$perfil" --allow-file-access-from-files `
    --virtual-time-budget=3000 "--window-size=$janela" "--screenshot=$png" $url 2>$null | Out-Null
  Start-Sleep -Milliseconds 300
  "{0}  {1}" -f $png, (Test-Path $png)
}

# ?tema=claro fixa o modo e não salva nada no navegador (ver js\quiz.js).
$telas = [ordered]@{
  '01-inicio'            = '?tema=claro#inicio'
  '02-por-livro'         = '?tema=claro#livros'
  '03-pergunta'          = '?tema=claro&q=MAT-002#quiz/livro-40'
  '04-dica-aberta'       = '?tema=claro&q=MAT-002&dica=1#quiz/livro-40'
  '05-resposta-certa'    = '?tema=claro&q=MAT-002&resp=certa#quiz/livro-40'
  '06-resposta-errada'   = '?tema=claro&q=GEN-001&resp=errada#quiz/geral'
  '07-escuro-pergunta'   = '?tema=escuro&q=REV-001#quiz/nt'
  '08-escuro-errada'     = '?tema=escuro&q=REV-001&resp=errada#quiz/nt'
  '09-escuro-inicio'     = '?tema=escuro#inicio'
  '10-sobre'             = '?tema=claro&sobre=1#inicio'
  '11-sobre-escuro'      = '?tema=escuro&sobre=1#inicio'
  '13-por-livro-escuro'  = '?tema=escuro#livros'
  '14-pergunta-verde'    = '?tema=claro&cor=verde&q=MAT-002#quiz/livro-40'
  '15-errada-azul-escuro' = '?tema=escuro&cor=azul&q=GEN-001&resp=errada#quiz/geral'
  '16-certa-vinho'       = '?tema=claro&cor=vinho&q=REV-001&resp=certa#quiz/livro-66'
  '17-placar-final-livro' = '?tema=claro&fim=24#quiz/livro-40'
  '18-placar-final-geral-escuro' = '?tema=escuro&fim=1100#quiz/geral'
  '19-indicar-copiado'   = '?tema=claro&indicar=1#inicio'
  '20-versiculos-numeros' = '?tema=claro&q=GEN-010&resp=certa#quiz/geral'
  '21-desafio-livro-claro' = '?tema=claro&fim=6#quiz/livro-64'
  '22-desafio-livro-escuro' = '?tema=escuro&fim=5&feitos=64:6#quiz/livro-65'
  '23-desafio-testamento' = '?tema=claro&fim=20&feitos=40:28,42:27,43:30,44:25,66:24#quiz/livro-57'
  '24-desafio-geral'     = '?tema=claro&fim=1100#quiz/geral'
  '25-por-livro-feitos'  = '?tema=claro&feitos=1:27,8:12,19:30,40:24,64:6,65:5,66:22#livros'
}
# Uma captura de cada paleta (Padrão, Azul, Vinho, Verde), claro e escuro, na tela inicial.
foreach ($cor in 'padrao','azul','vinho','verde') {
  foreach ($modo in 'claro','escuro') { $telas["12-inicio-$cor-$modo"] = "?tema=$modo&cor=$cor#inicio" }
}
foreach ($t in $telas.Keys) {
  Capturar $telas[$t] "$t-celular" 'celular'
  Capturar $telas[$t] "$t-pc" 'pc' 768
}

# Teste do sorteio: o resultado sai no texto da página (--dump-dom).
$teste = 'file:///' + ((Join-Path $PSScriptRoot 'teste-sorteio.html') -replace '\\', '/')
$domArq = Join-Path $env:TEMP 'quiz-arc1911-teste-dom.txt'
Start-Process -FilePath $edge -Wait -NoNewWindow -RedirectStandardOutput $domArq -ArgumentList `
  '--headless', '--disable-gpu', '--allow-file-access-from-files', "--user-data-dir=`"$perfil-teste`"", '--virtual-time-budget=8000', '--dump-dom', $teste
$texto = [IO.File]::ReadAllText($domArq, [Text.Encoding]::UTF8)
if ($texto -match '(?s)<pre id="r">(.*?)</pre>') { $res = $Matches[1] } else { $res = 'FALHOU: sem resultado' }
$res = $res -replace '&lt;','<' -replace '&gt;','>' -replace '&amp;','&'
$res
[IO.File]::WriteAllText((Join-Path $out 'teste-sorteio.txt'), $res, (New-Object Text.UTF8Encoding $false))
