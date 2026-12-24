@echo off
REM Testlauncher: erzwingt den prozeduralen Orb, egal was in nexus.toml steht.
set NEXUS_ORB_STYLE=orb
call "%~dp0run.bat" %*
