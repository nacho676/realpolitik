@echo off
rem Reads SETTINGS.txt and applies every option. Instructions are inside SETTINGS.txt
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0herramientas\settings_apply.ps1"
if errorlevel 1 echo.& echo ERROR: nothing was applied. Read the message above.
echo.
pause
