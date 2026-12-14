@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" (
  echo Drag the official SV3DS 0.1.226 CIA onto this BAT.
  pause
  exit /b 1
)
where py >nul 2>nul
if errorlevel 1 (
  python "%~dp0build_lite.py" "%~1"
) else (
  py -3 "%~dp0build_lite.py" "%~1"
)
if errorlevel 1 echo Build failed. Read the error above.
pause
