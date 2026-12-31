# Laptop rules (user, 2026-12-31). Call before every heavy job, and with -Break after each render part and after the voice.
# cool.ps1 -Check   shows the state only.   -Long  a long job: also needs the charger and the night (22:00-06:00); -Now skips the night.
param([switch]$Check, [switch]$Break, [switch]$Long, [switch]$Now, [int]$Hot = 85, [int]$GpuHot = 80, [int]$MaxMinutes = 720)
$smi = Get-ChildItem "$env:windir\System32\DriverStore\FileRepository" -Directory -Filter 'nv*' -EA SilentlyContinue | ForEach-Object { Join-Path $_.FullName 'nvidia-smi.exe' } | Where-Object { Test-Path $_ } | Select-Object -First 1
function Get-State {
    $z = @(Get-CimInstance Win32_PerfRawData_Counters_ThermalZoneInformation -EA SilentlyContinue | ForEach-Object { $_.HighPrecisionTemperature / 10 - 273.15 }) | Measure-Object -Maximum
    $g = if ($smi) { "$(& $smi --query-gpu=temperature.gpu --format=csv,noheader 2>$null)".Trim() -as [int] }
    $p = @(Get-CimInstance Win32_Process -Filter "Name LIKE 'UnrealEditor%' OR Name LIKE 'blender%' OR (Name LIKE 'python%' AND CommandLine LIKE '%VoxCPM2%')" | ForEach-Object { $_.Name })
    $c = (Get-CimInstance -Namespace root\wmi BatteryStatus -EA SilentlyContinue | Select-Object -First 1).PowerOnline
    [pscustomobject]@{ Heat = $(if ($z.Count) { [math]::Round($z.Maximum) }); Gpu = $g; Busy = $p; Charger = $c }
}
function Get-Why($s) {
    if ($null -eq $s.Heat) { 'heat cannot be read' }
    if ($s.Heat -ge $Hot) { "laptop $($s.Heat) C" }
    if ($s.Gpu -ge $GpuHot) { "graphics $($s.Gpu) C" }
    if ($s.Busy) { "other heavy job: $($s.Busy -join ', ')" }
    if ($Long -and -not $s.Charger) { 'charger is out' }
    if ($Long -and -not $Now -and (Get-Date).Hour -ge 6 -and (Get-Date).Hour -lt 22) { 'waiting for the night' }
}
if ($Check) { $s = Get-State; "heat $($s.Heat) C, graphics $($s.Gpu) C, charger $($s.Charger), busy: $($s.Busy -join ', ')"; "wait for: $((Get-Why $s) -join '; ')"; exit 0 }
if ($Break) { Start-Sleep 120 }
$end = (Get-Date).AddMinutes($MaxMinutes); $last = ''
while ($true) {
    $w = (Get-Why (Get-State)) -join '; '
    if (-not $w) { "COOL OK $(Get-Date -Format HH:mm)"; exit 0 }
    $kind = $w -replace '\d+ C', 'hot'; if ($kind -ne $last) { "$(Get-Date -Format HH:mm) waiting: $w"; $last = $kind }
    if ((Get-Date) -gt $end) { "GAVE UP: $w"; exit 1 }
    Start-Sleep 20
}