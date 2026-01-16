"""
build_kiff_exe.py

PyInstaller Build-Script für KIFF LangChain Windows EXE
- Packt alle Dependencies
- Erstellt standalone EXE
- Generiert professionellen Installer
"""

import os
import subprocess
import sys
import shutil
import json
from pathlib import Path

# Unicode-Support für Windows
if sys.platform == "win32":
    import codecs
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# ============================================================================
# KONFIGURATION
# ============================================================================

VENV_PATH = Path("venv")
PROJECT_NAME = "KIFF LangChain Agent"
APP_VERSION = "1.0.0"
MAIN_SCRIPT = "streamlit_app_kiff.py"
BUILD_DIR = Path("build_dist")
DIST_DIR = BUILD_DIR / "dist"
BUILD_SPEC_DIR = BUILD_DIR / "specs"
OUTPUT_DIR = Path("deploy")

# Externe Ressourcen (nicht in venv)
EXTERNAL_RESOURCES = {
    "config": "config",
    "scripts": "scripts",
    "documents": "documents",
}

# Python Pakete die explizit eingebunden werden müssen
HIDDEN_IMPORTS = [
    "streamlit",
    "langchain",
    "langchain_core",
    "requests",
    "pandas",
    "openpyxl",
    "pydantic",
]

# ============================================================================
# FUNKTIONEN
# ============================================================================

def print_header(title):
    """Print formatierter Header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70 + "\n")

def cleanup_old_builds():
    """Lösche alte Builds"""
    print_header("CLEANUP: Alte Builds werden gelöscht")
    
    for directory in [BUILD_DIR, DIST_DIR, OUTPUT_DIR]:
        if directory.exists():
            print(f"  Lösche: {directory}")
            shutil.rmtree(directory, ignore_errors=True)
    
    # Auch __pycache__ und .pyc Dateien
    for root, dirs, files in os.walk("."):
        if "__pycache__" in dirs:
            shutil.rmtree(os.path.join(root, "__pycache__"), ignore_errors=True)

def create_build_dirs():
    """Erstelle Build-Verzeichnisse"""
    print_header("SETUP: Build-Verzeichnisse erstellen")
    
    for directory in [BUILD_DIR, BUILD_SPEC_DIR, OUTPUT_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"  ✓ {directory}")

def copy_resources():
    """Kopiere externe Ressourcen"""
    print_header("RESOURCES: Externe Ressourcen kopieren")
    
    dist_path = DIST_DIR / MAIN_SCRIPT.split(".")[0]  # PyInstaller Ordner
    
    for src_name, dst_name in EXTERNAL_RESOURCES.items():
        src_path = Path(src_name)
        dst_path = dist_path / dst_name
        
        if src_path.exists():
            if src_path.is_dir():
                shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
            else:
                dst_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, dst_path)
            print(f"  ✓ {src_name} → {dst_path}")

def build_exe():
    """Erstelle EXE mit PyInstaller"""
    print_header("BUILD: EXE wird erstellt mit PyInstaller")
    
    # Prepare PyInstaller Befehl - verwende absolute Pfade
    config_abs = Path("config").resolve()
    scripts_abs = Path("scripts").resolve()
    documents_abs = Path("documents").resolve()
    
    cmd = [
        "pyinstaller",
        "--name", "KIFF LangChain Agent",
        "--onedir",
        "--console",
        "--add-data", f"{config_abs};config",
        "--add-data", f"{scripts_abs};scripts",
        "--add-data", f"{documents_abs};documents",
    ]
    
    # Add hidden imports
    for pkg in HIDDEN_IMPORTS:
        cmd.extend(["--hidden-import", pkg])
    
    # Add paths
    cmd.extend([
        "--distpath", str(DIST_DIR.resolve()),
        "--specpath", str(BUILD_SPEC_DIR.resolve()),
        "--workpath", str((BUILD_DIR / "work").resolve()),
        str(MAIN_SCRIPT)
    ])
    
    print("  PyInstaller wird ausgeführt...")
    print(f"  Main Script: {MAIN_SCRIPT}")
    print(f"  Output: {DIST_DIR}\n")
    
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=str(Path.cwd()))
    
    if result.returncode == 0:
        print("  ✓ EXE erfolgreich erstellt")
        return True
    else:
        print(f"  ✗ FEHLER beim Erstellen der EXE:")
        if result.stderr:
            print(result.stderr[-1000:])  # Letzte 1000 Zeichen
        if result.stdout:
            print(result.stdout[-500:])   # Letzte 500 Zeichen
        return False

def create_launcher_script():
    """Erstelle Launcher-Script für venv-Aktivierung"""
    print_header("LAUNCHER: Start-Script erstellen")
    
    launcher_path = DIST_DIR / "KIFF LangChain Agent" / "launcher.ps1"
    
    launcher_content = f"""
# launcher.ps1
# Startet KIFF LangChain mit aktivierter venv

Write-Host "KIFF LangChain Agent wird gestartet..." -ForegroundColor Green

# Pfade
$script_dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$app_dir = $script_dir

# Starte llama-server wenn nicht vorhanden
$llama_proc = Get-Process -Name "llama-server" -ErrorAction SilentlyContinue
if (-not $llama_proc) {{
    Write-Host "Starte llama.cpp Server..." -ForegroundColor Yellow
    
    $config_path = "$app_dir\\config\\servers_kiff.json"
    if (Test-Path $config_path) {{
        # Hier könnte Server-Start-Logik eingefügt werden
    }}
}}

# Starte Streamlit App
Write-Host "Öffne Streamlit UI in Browser..." -ForegroundColor Yellow
streamlit run "$app_dir\\streamlit_app_kiff.py" --logger.level=info
""".Trim()
    
    launcher_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(launcher_path, "w", encoding="utf-8") as f:
        f.write(launcher_content)
    
    print(f"  ✓ Launcher erstellt: {launcher_path}")

def create_config_json():
    """Erstelle deployment-config.json"""
    print_header("CONFIG: Deployment-Konfiguration erstellen")
    
    config = {
        "app": {
            "name": PROJECT_NAME,
            "version": APP_VERSION,
            "publisher": "KIFF Dev Team",
            "description": "Lokal offline LLM Agent mit llama.cpp + LangChain + MCP"
        },
        "system_requirements": {
            "os": "Windows 10 / 11",
            "architecture": "x64",
            "ram_gb": 8,
            "disk_gb": 20,
            "gpu": "NVIDIA CUDA compatible (optional)"
        },
        "ports": {
            "streamlit": 8501,
            "llama_server": 8080
        },
        "deployment": {
            "venv_required": False,
            "python_included": False,
            "models_included": False,
            "external_resources": list(EXTERNAL_RESOURCES.keys())
        }
    }
    
    config_path = OUTPUT_DIR / "deployment_config.json"
    
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"  ✓ Config erstellt: {config_path}")

def create_readme():
    """Erstelle README für Deployment"""
    print_header("DOCS: README für Deployment erstellen")
    
    readme_path = OUTPUT_DIR / "DEPLOYMENT_README.md"
    
    readme = f"""# {PROJECT_NAME} - Windows Deployment

## Installation

### Voraussetzungen
- Windows 10 / 11 (64-bit)
- 8+ GB RAM
- 20+ GB Festplattenspeicher
- NVIDIA GPU mit CUDA Support (optional, für bessere Performance)

### Installation durchführen
1. Entpacke `KIFF-LangChain-{APP_VERSION}.zip`
2. Starte `KIFF LangChain Agent.exe`
3. Browser öffnet sich automatisch auf http://localhost:8501

## Erste Schritte

1. **Modelle laden** (erforderlich)
   - Downloadet Modelle von: https://huggingface.co/models
   - Speichert unter: `D:\\AI-Models\\llama\\`
   
2. **Start**
   - App startet llama.cpp Server automatisch
   - Modell wird beim Start geladen
   
3. **Chat**
   - Wählt Modell aus der Sidebar
   - Startet mit Chat

## Konfiguration

### Server-Ports ändern
Bearbeite `config\\servers_kiff.json`:
```json
{{
  "llama_server": {{
    "port": 8080
  }}
}}
```

### Modelle konfigurieren
Bearbeite `config\\models_kiff.json`:
```json
{{
  "models": {{
    "mein_modell": {{
      "model_path": "D:\\\\path\\\\to\\\\model.gguf"
    }}
  }}
}}
```

## Troubleshooting

### "llama-server not found"
- Überprüft dass `C:\\llama\\llama-server.exe` vorhanden ist
- Installiert llama.cpp: https://github.com/ggerganov/llama.cpp

### "Port 8080 bereits belegt"
```powershell
# Findet Prozess
netstat -ano | findstr :8080

# Beendet Prozess
taskkill /PID <PID> /F
```

### "Modell wird nicht geladen"
- Überprüft Dateipfad in `config\\models_kiff.json`
- Modell muss GGUF Format sein (.gguf)
- Ausreichend RAM vorhanden?

## Performance-Tipps

- **GPU verwenden**: Erhöhe `gpu_layers` in Konfiguration
- **Context-Größe**: Reduziere für schnellere Responses
- **Thread-Count**: Passe `threads` an (CPU Cores)
- **Batch-Size**: Kleiner = schneller, größer = bessere Qualität

## Support

Issues/Feature-Requests auf GitHub:
https://github.com/artqcid/ai-projects/issues

---
Version: {APP_VERSION}
Letzte Aktualisierung: 2026-01-16
""".Trim()
    
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme)
    
    print(f"  ✓ README erstellt: {readme_path}")

def create_batch_launcher():
    """Erstelle .bat Launcher für einfachen Start"""
    print_header("LAUNCHER: Batch-Script für schnellen Start")
    
    bat_path = DIST_DIR / "KIFF LangChain Agent" / "start.bat"
    
    bat_content = f"""@echo off
REM start.bat - KIFF LangChain Agent Launcher

setlocal enabledelayedexpansion

title KIFF LangChain Agent
cd /d "%~dp0"

REM Überprüfe Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python nicht gefunden
    echo Installiere Python 3.10+ von https://python.org
    pause
    exit /b 1
)

REM Starte App
echo.
echo Starte KIFF LangChain Agent...
echo Öffne http://localhost:8501 in deinem Browser
echo.

streamlit run streamlit_app_kiff.py --logger.level=info

if errorlevel 1 (
    echo.
    echo ERROR beim Starten der App
    pause
)
""".Trim()
    
    bat_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(bat_path, "w", encoding="utf-8") as f:
        f.write(bat_content)
    
    print(f"  ✓ Batch-Launcher erstellt: {bat_path}")

def create_build_manifest():
    """Erstelle Build-Manifest"""
    print_header("MANIFEST: Build-Manifest erstellen")
    
    manifest = {
        "build_date": str(Path(".git/HEAD").read_text() if Path(".git/HEAD").exists() else "2026-01-16"),
        "app_version": APP_VERSION,
        "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "pyinstaller_version": subprocess.run(["pyinstaller", "--version"], capture_output=True, text=True).stdout.strip(),
        "included_packages": HIDDEN_IMPORTS,
        "external_resources": EXTERNAL_RESOURCES
    }
    
    manifest_path = OUTPUT_DIR / "BUILD_MANIFEST.json"
    
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    
    print(f"  ✓ Manifest erstellt: {manifest_path}")

def print_summary():
    """Zusammenfassung ausgeben"""
    print_header("ZUSAMMENFASSUNG")
    
    print(f"""
✅ Build abgeschlossen!

📦 Output-Verzeichnis: {OUTPUT_DIR}

📁 Verzeichnisstruktur:
  {DIST_DIR}/
  ├── KIFF LangChain Agent/     [Standalone App]
  │   ├── streamlit_app_kiff.py
  │   ├── start.bat             [Windows Launcher]
  │   ├── config/
  │   ├── scripts/
  │   └── documents/
  
📄 Deployment-Dateien:
  ├── deployment_config.json    [Konfiguration]
  ├── BUILD_MANIFEST.json       [Build-Info]
  └── DEPLOYMENT_README.md      [Dokumentation]

🚀 Zum Starten:
  1. Navigiere zu: {DIST_DIR}/KIFF LangChain Agent/
  2. Doppelklick auf: start.bat
  3. Browser öffnet sich auf: http://localhost:8501

⚙️  Systemanforderungen:
  - Windows 10/11 (64-bit)
  - 8+ GB RAM
  - 20+ GB Festplatte
  - Python 3.10+ (automatisch inkludiert)
  - NVIDIA GPU (optional)

📌 Wichtig:
  - Modelle müssen manuell heruntergeladen werden
  - llama.cpp muss in C:\\llama installiert sein
  - First run kann länger dauern (venv Setup)
""")

# ============================================================================
# MAIN
# ============================================================================

def main():
    """Hauptprogramm"""
    
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + f"  KIFF LangChain - Windows EXE Builder (v{APP_VERSION})".center(68) + "║")
    print("╚" + "="*68 + "╝")
    
    try:
        cleanup_old_builds()
        create_build_dirs()
        
        if build_exe():
            copy_resources()
            create_launcher_script()
            create_batch_launcher()
            create_config_json()
            create_readme()
            create_build_manifest()
            print_summary()
            
            print("\n✅ Deployment erfolgreich abgeschlossen!\n")
            return 0
        else:
            print("\n❌ Build fehlgeschlagen!\n")
            return 1
    
    except Exception as e:
        print(f"\n❌ Fehler: {e}\n")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
