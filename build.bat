@echo off
REM build.bat - KIFF LangChain EXE Builder
REM Einfaches Build-Script für Windows

setlocal enabledelayedexpansion

title KIFF LangChain Builder
cd /d "%~dp0"

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║           KIFF LangChain - Windows EXE Builder                 ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Überprüfe Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python nicht gefunden
    echo Installiere Python 3.10+ von https://python.org
    pause
    exit /b 1
)

REM Überprüfe venv
if not exist "venv\Scripts\python.exe" (
    echo ERROR: Virtual Environment nicht gefunden
    echo Führe erst aus: python -m venv venv
    pause
    exit /b 1
)

REM Aktiviere venv
call venv\Scripts\activate.bat

REM Überprüfe PyInstaller
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo.
    echo [1] Installiere PyInstaller...
    pip install pyinstaller -q
    if errorlevel 1 (
        echo ERROR: PyInstaller Installation fehlgeschlagen
        pause
        exit /b 1
    )
    echo ✓ PyInstaller installiert
)

echo.
echo [2] Starte Build-Prozess...
echo.

REM Führe Python-Script aus
python build_kiff_exe.py

if errorlevel 1 (
    echo.
    echo ✗ Build fehlgeschlagen
    pause
    exit /b 1
)

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                    BUILD ABGESCHLOSSEN                         ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.
echo Die EXE ist verfügbar unter:
echo   build_dist\dist\KIFF LangChain Agent\
echo.
echo Zum Testen ausführen:
echo   start.bat
echo.
echo Zum Erstellen eines Installers:
echo   1. Installiere NSIS: https://nsis.sourceforge.io
echo   2. Führe aus: makensis build_dist\specs\KIFF_installer.nsi
echo.

pause
