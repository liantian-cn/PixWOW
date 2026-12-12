@echo off
setlocal
title PixForeverWarriorTank
pushd "%~dp0..\PixForeverWarriorTank"
if errorlevel 1 (
    echo Failed to open the application directory.
    pause
    exit /b 1
)

if not exist "C:\python\pythonw.exe" (
    echo C:\python\pythonw.exe was not found. Install Python to C:\python, then try again.
    popd
    pause
    exit /b 1
)

powershell.exe -NoProfile -Command "try { Start-Process -FilePath 'C:\python\pythonw.exe' -ArgumentList '-m','pix' -WorkingDirectory (Get-Location).Path -WindowStyle Normal -ErrorAction Stop | Out-Null; exit 0 } catch { Write-Host $_.Exception.Message; exit 1 }"
set "launch_exit_code=%errorlevel%"
popd
if not "%launch_exit_code%"=="0" (
    echo Failed to start PixForeverWarriorTank.
    pause
)
exit /b %launch_exit_code%
