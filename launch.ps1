$ErrorActionPreference = 'Stop'
if (Get-Command py -ErrorAction SilentlyContinue) { & py -3 "$PSScriptRoot\scripts\aiwa.py" web }
elseif (Get-Command python -ErrorAction SilentlyContinue) { & python "$PSScriptRoot\scripts\aiwa.py" web }
else { Write-Error 'Install Python 3.10+ from python.org first.' }
