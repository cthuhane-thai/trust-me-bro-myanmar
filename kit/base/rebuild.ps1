# .\rebuild.ps1 -Voice "final voice"   : takes the new voice, then makes timing, subtitles, sound list and mix again. Stops at the first problem.
param([string]$Voice = "final voice")
Set-Location $PSScriptRoot; $env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path "..\$Voice.srt")) { "STOP: ..\$Voice.srt is missing"; exit 1 }
python times.py ".." $Voice; if ($LASTEXITCODE) { "FAILED times"; exit 1 }
python cards1.py subs | Select-Object -Last 3; if ($LASTEXITCODE) { "FAILED subtitles"; exit 1 }
$o = .\run.ps1 -Script .\act1.py -More "events" -Tag T -Seconds 500; $o | Select-Object -Last 3; if ($o -notcontains 'FINISHED OK') { "FAILED events"; exit 1 }
python mix2.py; if ($LASTEXITCODE) { "FAILED mix"; exit 1 }
Copy-Item mix.wav mix_v1.wav -Force; python lift_voice.py; if ($LASTEXITCODE) { "FAILED lift"; exit 1 }; "REBUILD OK"
