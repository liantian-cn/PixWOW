$ErrorActionPreference = 'Stop'

Push-Location -LiteralPath $PSScriptRoot
try {
    & 'C:\python\python.exe' build.py
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
