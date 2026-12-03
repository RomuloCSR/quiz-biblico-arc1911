# Quiz Bíblico ARC-1911: ícones do Windows (.ico) e do Linux (.png) a partir de app\_capturas\00-icone-512.png
# (que é gerado de app\ui\icone.svg por gerar-icones.ps1). Mesmo desenho do APK.
# Uso: powershell -ExecutionPolicy Bypass -File app\ferramentas\gerar-icones-pc.ps1
Add-Type -AssemblyName System.Drawing
$app = Split-Path -Parent $PSScriptRoot
& (Join-Path $PSScriptRoot 'gerar-icones.ps1') | Out-Null   # desenha o 512 px a partir do icone.svg
$origem = Join-Path $env:TEMP 'quiz-icone\quadrado-512.png'
$grande = [Drawing.Image]::FromFile($origem)

function Reduzir([int]$n) {
  $bmp = New-Object Drawing.Bitmap $n, $n, ([Drawing.Imaging.PixelFormat]::Format32bppArgb)
  $g = [Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::HighQuality
  $g.PixelOffsetMode = [Drawing.Drawing2D.PixelOffsetMode]::HighQuality
  $g.Clear([Drawing.Color]::Transparent)
  $g.DrawImage($grande, 0, 0, $n, $n)
  $g.Dispose()
  $ms = New-Object IO.MemoryStream
  $bmp.Save($ms, [Drawing.Imaging.ImageFormat]::Png)
  $bmp.Dispose()
  return ,$ms.ToArray()
}

# .ico com imagens PNG dentro (Windows Vista ou mais novo)
$tamanhos = 16, 24, 32, 48, 64, 128, 256
$imgs = @(); foreach ($t in $tamanhos) { $imgs += ,(Reduzir $t) }
$ico = New-Object IO.MemoryStream
$w = New-Object IO.BinaryWriter $ico
$w.Write([uint16]0); $w.Write([uint16]1); $w.Write([uint16]$tamanhos.Count)
$pos = 6 + 16 * $tamanhos.Count
for ($i = 0; $i -lt $tamanhos.Count; $i++) {
  $t = $tamanhos[$i]; $b = if ($t -ge 256) { 0 } else { $t }
  $w.Write([byte]$b); $w.Write([byte]$b); $w.Write([byte]0); $w.Write([byte]0)
  $w.Write([uint16]1); $w.Write([uint16]32); $w.Write([uint32]$imgs[$i].Length); $w.Write([uint32]$pos)
  $pos += $imgs[$i].Length
}
foreach ($d in $imgs) { $w.Write($d) }
$w.Flush()
$destIco = Join-Path $app 'windows\src\quiz.ico'
[IO.File]::WriteAllBytes($destIco, $ico.ToArray())
"$destIco  $($ico.Length) bytes"

# Linux: 256 px para o menu (.desktop)
$destPng = Join-Path $app 'linux\quiz-biblico.png'
New-Item -ItemType Directory -Force (Split-Path $destPng) | Out-Null
[IO.File]::WriteAllBytes($destPng, (Reduzir 256))
"$destPng"
$grande.Dispose()
