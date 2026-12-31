# .\render_parts.ps1 -Width 540   (or 1080). Laptop rules: night and charger only (-Now = the user asked for daytime), 2 minute cooling break after each part. Renders the film in 25 second parts, skips finished parts, then joins them. Stops itself if the laptop is busy.
param([int]$Width = 540, [int]$Step = 25, [switch]$Now)
$cool = "$PSScriptRoot\..\..\kit\cool.ps1"; $first = $true
Set-Location $PSScriptRoot; $total = (Get-Content "$PSScriptRoot\events.json" -Raw | ConvertFrom-Json).end; $all = [int][math]::Round($total * 30)
$newest = (Get-ChildItem "$PSScriptRoot\events.json", "$PSScriptRoot\times.json", "$PSScriptRoot\*.py", "$PSScriptRoot\pics\*.png" | Where-Object { $_.Name -notlike "_*" } | Sort-Object LastWriteTime | Select-Object -Last 1).LastWriteTime   # parts made before the last change are made again
Get-ChildItem "$PSScriptRoot\parts\${Width}_*" -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -lt $newest } | ForEach-Object { New-Item -ItemType Directory "$PSScriptRoot\parts\old" -Force | Out-Null; Move-Item $_.FullName "$PSScriptRoot\parts\old" -Force }
function Test-Ready { $f = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB; if (Get-Process UnrealEditor*, blender -ErrorAction SilentlyContinue) { "STOP: Unreal or Blender is open"; return }; if ($f -lt 8) { "STOP: only $([math]::Round($f,1)) GB memory free"; return }; if ((Get-PSDrive E).Free -lt 20GB) { "STOP: E: is nearly full"; return }; "ok" }
for ($a = 0; $a -lt $total; $a += $Step) {
  $b = [math]::Min([double]($a + $Step), [double]$total); $n = "{0}_{1:d5}_{2:d5}.mp4" -f $Width, ($a * 30), ([int][math]::Round($b * 30) - 1); $k = "$PSScriptRoot\parts\$n.ok"; if ((Test-Path $k) -and ((Get-Item $k).LastWriteTime -gt $newest)) { continue }
  $r = & $cool -Long -Now:$Now -Break:(-not $first); if ("$r" -match "GAVE UP") { $r; exit 1 }; $first = $false
  $end = (Get-Date).AddMinutes(720); while ($true) { $r = Test-Ready; if ($r -eq 'ok') { break }; if ((Get-Date) -gt $end) { $r; exit 1 }; Start-Sleep 10 }
  $o = .\run.ps1 -Script "$PSScriptRoot\act1.py" -More "part:${Width}:${a}:$b" -Tag P -Seconds 1200; if ($o -notcontains 'FINISHED OK') { $o | Select-Object -Last 8; "FAILED part $n"; exit 1 }; New-Item -ItemType File "$PSScriptRoot\parts\$n.ok" -Force | Out-Null; "done $n" }
& $cool -Break -Long -Now:$Now | Select-Object -Last 1
.\run.ps1 -Script "$PSScriptRoot\join.py" -More "$Width" -Tag J -Seconds 1200 | Select-Object -Last 2


