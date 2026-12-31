# .\queue.ps1 "sheet:S01-S06" "look:S05:1,2"  : waits until no other Blender or Unreal is open (never closes them), then makes the check pictures one group at a time.
param([Parameter(ValueFromRemainingArguments)][string[]]$Jobs)
Set-Location $PSScriptRoot
foreach ($j in $Jobs) {
  $end = (Get-Date).AddHours(6)
  while ($true) { $f = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB; if (-not (Get-Process blender*, UnrealEditor* -ErrorAction SilentlyContinue) -and $f -gt 4) { break }; if ((Get-Date) -gt $end) { "GAVE UP $j"; exit 1 }; Start-Sleep 3 }
  "== $j $(Get-Date -Format HH:mm:ss)"; .\run.ps1 -Script .\act1.py -More $j -Tag Q -Seconds 400 | Where-Object { $_ -notmatch '^S\d\d \[' } | Select-Object -Last 9; Start-Sleep 2 }
