@echo off
setlocal
set PATH=%~dp0ffmpeg;%PATH%
if not defined KUKKIRI_WEIGHTS_ROOT set KUKKIRI_WEIGHTS_ROOT=%~dp0models
"%~dp0python.exe" -m kukkiri %*
