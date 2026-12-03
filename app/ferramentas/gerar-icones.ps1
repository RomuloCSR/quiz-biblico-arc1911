# Quiz Bíblico ARC-1911: gera os PNG do ícone (Android antigo, mipmap-*dpi) a partir de app\ui\icone.svg.
# O Android 8+ usa o adaptive icon (mipmap-anydpi-v26, vetor). Uso: powershell -File app\ferramentas\gerar-icones.ps1
Add-Type -AssemblyName System.Drawing
$app  = Split-Path -Parent $PSScriptRoot
$svg  = Join-Path $app 'ui\icone.svg'
$res  = Join-Path $app 'android\app\src\main\res'
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$tmp  = Join-Path $env:TEMP 'quiz-icone'
New-Item -ItemType Directory -Force $tmp | Out-Null
$svgTexto = [IO.File]::ReadAllText($svg, [Text.Encoding]::UTF8)

foreach ($forma in 'quadrado', 'redondo') {
  $raio = if ($forma -eq 'redondo') { '50%' } else { '0' }
  $html = "<!DOCTYPE html><html><head><meta charset='utf-8'><style>html,body{margin:0;background:transparent}" +
          "div{width:512px;height:512px;border-radius:$raio;overflow:hidden}svg{width:512px;height:512px;display:block}</style></head>" +
          "<body><div>$svgTexto</div></body></html>"
  if ($forma -eq 'redondo') { $html = $html.Replace('rx="24"', 'rx="0"') }
  $pagina = Join-Path $tmp "$forma.html"
  [IO.File]::WriteAllText($pagina, $html, (New-Object Text.UTF8Encoding $false))
  $png = Join-Path $tmp "$forma-512.png"
  & $edge --headless --disable-gpu --hide-scrollbars --default-background-color=00000000 `
    --user-data-dir="$tmp\perfil" --window-size=512,512 "--screenshot=$png" ('file:///' + ($pagina -replace '\\', '/')) 2>$null | Out-Null
  Start-Sleep -Milliseconds 400
  $grande = [Drawing.Image]::FromFile($png)
  $tamanhos = [ordered]@{ 'mdpi' = 48; 'hdpi' = 72; 'xhdpi' = 96; 'xxhdpi' = 144; 'xxxhdpi' = 192 }
  foreach ($d in $tamanhos.Keys) {
    $n = $tamanhos[$d]
    $bmp = New-Object Drawing.Bitmap $n, $n, ([Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $g = [Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::HighQuality
    $g.PixelOffsetMode = [Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $g.Clear([Drawing.Color]::Transparent)
    $g.DrawImage($grande, 0, 0, $n, $n)
    $g.Dispose()
    $pasta = Join-Path $res "mipmap-$d"
    New-Item -ItemType Directory -Force $pasta | Out-Null
    $nome = if ($forma -eq 'redondo') { 'ic_quiz_round.png' } else { 'ic_quiz.png' }
    $bmp.Save((Join-Path $pasta $nome), [Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
    "{0}  {1}x{1}" -f (Join-Path $pasta $nome), $n
  }
  $grande.Dispose()
}
Copy-Item (Join-Path $tmp 'quadrado-512.png') (Join-Path $app '_capturas\00-icone-512.png') -Force
