# Runs a Blender script without a window and shows what it printed.
param([Parameter(Mandatory)][string]$Script, [string[]]$More = @(), [int]$Seconds = 120, [string]$Tag = "")
$log = "$PSScriptRoot\last_run$Tag.txt"; while (Get-Process blender -ErrorAction SilentlyContinue) { Start-Sleep 1 }; while (Test-Path $log) { Remove-Item $log -ErrorAction SilentlyContinue; Start-Sleep -Milliseconds 300 }
$wrap = "$PSScriptRoot\_wrap$Tag.py"
$s = (Resolve-Path $Script).Path.Replace('\', '/')
Set-Content $wrap -Encoding utf8 -Value @"
import sys, traceback, runpy, os
import ctypes; k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p; k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)   # lower priority from the start
f = open(r'$log', 'w', encoding='utf-8', buffering=1)
sys.stdout = sys.stderr = f
try:
    runpy.run_path('$s', run_name='__main__')
    print('FINISHED OK')
except BaseException:
    traceback.print_exc(); print('FAILED')
f.flush()
os._exit(0)
"@
$a = @('--background', '--factory-startup', '--python', "`"$wrap`"") + $(if ($More) { @('--') + $More })
Start-Process "$env:LOCALAPPDATA\Microsoft\WindowsApps\blender-launcher.exe" -ArgumentList $a
$t = (Get-Date).AddSeconds($Seconds)
while ((Get-Date) -lt $t) { Start-Sleep 1; if ((Test-Path $log) -and (Select-String $log -Pattern '^(FINISHED OK|FAILED)' -Quiet)) { break } }
Get-Content $log
