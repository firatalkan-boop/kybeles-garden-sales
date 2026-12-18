# Renders a one-pager HTML file to a sharp PNG cropped to its content (for phone viewing).
# Copied 18 Dec 2026 from ai-personal-assistant/tools (Yapay Bey's format; Fırat: "prepare the one-pagers like Yapay Bey's").
# Usage: powershell -ExecutionPolicy Bypass -File tools\onepager_png.ps1 -Html "<full path>.html"
param([Parameter(Mandatory=$true)][string]$Html, [int]$Width = 820)
$Html = (Resolve-Path $Html).Path
$png = $Html -replace '\.html$','.png'
$tmp = $png -replace '\.png$','_raw.png'
$url = "file:///" + ($Html -replace '\\','/')
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 --window-size=$Width,2600 --screenshot="$tmp" $url 2>$null | Out-Null
for($i=0; $i -lt 20 -and -not (Test-Path $tmp); $i++){ Start-Sleep -Milliseconds 500 }
Add-Type -AssemblyName System.Drawing
$bmp = [System.Drawing.Bitmap]::FromFile($tmp)
$last = 0
for($y = $bmp.Height - 1; $y -ge 0 -and $last -eq 0; $y -= 2){
  for($x = 0; $x -lt $bmp.Width; $x += 4){ $c = $bmp.GetPixel($x,$y); if($c.R -lt 245 -or $c.G -lt 245 -or $c.B -lt 245){ $last = $y; break } }
}
$h = [Math]::Min($bmp.Height, $last + 40)
$crop = $bmp.Clone((New-Object System.Drawing.Rectangle 0,0,$bmp.Width,$h), $bmp.PixelFormat)
$bmp.Dispose()
$crop.Save($png, [System.Drawing.Imaging.ImageFormat]::Png); $crop.Dispose()
Remove-Item $tmp -Force
if($last -ge 2600*2 - 60){ Write-Output "WARNING: content may be cut off; shorten the text" }
Write-Output $png
