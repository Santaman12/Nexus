@echo off
REM Testlauncher: startet Nexus explizit mit SWG/Gigi-Maskottchen.
REM Ueberschreibt die nexus.toml-Einstellung [ui].orb_style fuer diese Session.
set NEXUS_ORB_STYLE=mascot
call "%~dp0run.bat" %*
