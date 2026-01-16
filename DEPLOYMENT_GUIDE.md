# 🚀 KIFF LangChain - Windows Deployment Guide

## Überblick

Dieses Dokument erklärt wie man **KIFF LangChain Agent** als eigenständige Windows EXE deployed.

---

## 🏗️ Build-Architektur

```
streamlit_app_kiff.py
    ↓
PyInstaller
    ↓
KIFF LangChain Agent.exe
    ├── venv (all dependencies)
    ├── streamlit server
    ├── config/
    ├── scripts/
    └── documents/
    
    ↓ (Optional)
NSIS Installer
    ↓
KIFF-LangChain-1.0.0-Setup.exe
```

---

## 📋 Voraussetzungen

### Für Build:
- Windows 10/11 (x64)
- Python 3.10+
- PyInstaller: `pip install pyinstaller`
- NSIS (für Installer): https://nsis.sourceforge.io/

### Für EXE-Ausführung:
- Windows 10/11 (x64)
- 8+ GB RAM
- 20+ GB Festplattenspeicher
- C:\llama\llama-server.exe
- D:\AI-Models\ (Modell-Dateien)

---

## 🛠️ Build-Prozess

### Schritt 1: Dependencies installieren
```powershell
cd langchain
.\venv\Scripts\Activate.ps1
pip install -r requirements_kiff.txt
pip install pyinstaller
```

### Schritt 2: Build-Script ausführen
```powershell
python build_kiff_exe.py
```

Dies erstellt:
- `build_dist/dist/KIFF LangChain Agent/` - Standalone App
- `deploy/deployment_config.json` - Konfiguration
- `deploy/BUILD_MANIFEST.json` - Build-Informationen

### Schritt 3 (Optional): NSIS Installer erstellen

**Installation NSIS:**
1. Download: https://nsis.sourceforge.io/Download
2. Install-Wizard durchführen
3. NSIS-Plugin installieren

**Installer bauen:**
```powershell
# NSIS Path
$nsis_path = "C:\Program Files (x86)\NSIS\makensis.exe"

# Installer erstellen
& $nsis_path "build_dist\specs\KIFF_installer.nsi"
```

Ergebnis: `deploy/KIFF-LangChain-1.0.0-Setup.exe`

---

## 📦 Deployment-Optionen

### Option 1: Standalone EXE (Portable)
```
deploy/
├── KIFF LangChain Agent/
│   ├── KIFF LangChain Agent.exe
│   ├── start.bat
│   ├── config/
│   └── ...
```

**Vorteil:**
- Keine Installation nötig
- Direkt ausführbar
- Portable (USB-Stick)

**Deployment:**
```powershell
# Zip für Distribution
Compress-Archive -Path "build_dist/dist" -DestinationPath "deploy/KIFF-LangChain-portable.zip"
```

### Option 2: NSIS Installer
```
deploy/KIFF-LangChain-1.0.0-Setup.exe
```

**Vorteil:**
- Professional Installation
- Start-Menu Einträge
- Add/Remove Programs
- Uninstaller
- Desktop-Shortcut

**Deployment:**
```powershell
# EXE verteilen
Copy-Item "deploy/KIFF-LangChain-1.0.0-Setup.exe" -Destination "Z:\Distribution\"
```

### Option 3: ZIP-Distribution
```powershell
$deploy_zip = "deploy/KIFF-LangChain-1.0.0.zip"

# Erstelle ZIP
Compress-Archive `
    -Path "build_dist/dist/KIFF LangChain Agent" `
    -DestinationPath $deploy_zip `
    -CompressionLevel Optimal

Write-Host "✓ Deployment-Package: $deploy_zip"
```

---

## 🚀 Distribution

### Methode 1: Cloud-Download (Empfohlen)
```
GitHub Releases:
  https://github.com/artqcid/ai-projects/releases/tag/v1.0.0
  
Files:
  - KIFF-LangChain-1.0.0-Setup.exe (Installer)
  - KIFF-LangChain-1.0.0-portable.zip (Portable)
  - DEPLOYMENT_README.md (Dokumentation)
```

### Methode 2: Interne Distribution
```powershell
# Auf Netzwerk-Share kopieren
Copy-Item "deploy/*" -Destination "\\network\share\KIFF" -Recurse

# E-Mail Link teilen
# Download: https://company-share.com/KIFF-LangChain-1.0.0-Setup.exe
```

### Methode 3: Auto-Updater
```powershell
# update_checker.ps1
# Überprüft auf neue Versionen

$latest_version = Invoke-RestMethod "https://api.github.com/repos/artqcid/ai-projects/releases/latest"
$installed_version = "1.0.0"

if ($latest_version.tag_name -gt $installed_version) {
    Write-Host "Update verfügbar: $($latest_version.tag_name)"
    # Download & Install
}
```

---

## 📋 Installation durch Benutzer

### Mit Installer (Einfach)
1. Download: `KIFF-LangChain-1.0.0-Setup.exe`
2. Doppelklick
3. Wizard durchlaufen
4. Auto-Start nach Installation

### Portable Variante (Keine Admin-Rechte)
1. Download: `KIFF-LangChain-1.0.0-portable.zip`
2. Entpacke ZIP
3. Öffne `KIFF LangChain Agent` Ordner
4. Doppelklick auf `start.bat`

---

## ⚙️ Konfiguration nach Installation

### 1. llama.cpp installieren
```powershell
# Download von:
# https://github.com/ggerganov/llama.cpp/releases

# Installiere nach: C:\llama
# Überprüfe:
Test-Path "C:\llama\llama-server.exe"  # Sollte True sein
```

### 2. Modelle herunterladen
```powershell
# Erstelle Ordner
mkdir "D:\AI-Models\llama"

# Download Modelle (z.B. von HuggingFace):
# llama2: https://huggingface.co/TheBloke/Llama-2-7B-Chat-Q4_K_M-GGUF
# mistral: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF

# Oder: Windows Download-Manager verwenden
```

### 3. Modelle in App konfigurieren
```powershell
# Öffne: C:\Program Files\KIFF LangChain Agent\config\models_kiff.json

# Bearbeite Pfade:
{
  "models": {
    "llama2": {
      "model_path": "D:\\AI-Models\\llama\\llama2\\llama2_7b_chat_uncensored.Q4_K_M.gguf",
      "is_default": true
    }
  }
}
```

---

## 🆘 Troubleshooting

### EXE startet nicht
```powershell
# Überprüfe Python Installation
python --version

# Aktiviere Debug-Modus
$env:STREAMLIT_LOGGER_LEVEL = "debug"
"C:\Program Files\KIFF LangChain Agent\start.bat"

# Überprüfe Logs
Get-Content "C:\Program Files\KIFF LangChain Agent\logs\*.log"
```

### Port 8080 belegt
```powershell
# Finde Prozess
netstat -ano | findstr :8080

# Beende es
taskkill /PID <PID> /F

# Oder: Ändere Port in config\servers_kiff.json
```

### Modell wird nicht geladen
```powershell
# Überprüfe Pfad
Test-Path "D:\AI-Models\llama\llama2\llama2_7b_chat_uncensored.Q4_K_M.gguf"

# Überprüfe Dateigröße
(Get-Item "D:\...\modell.gguf").Length / 1GB  # Sollte ~3-4 GB sein

# Überprüfe RAM
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory
```

---

## 📊 Performance-Optimierung

### Für schwache Hardware (4 GB RAM)
```json
{
  "gpu_layers": 5,
  "context_size": 1024,
  "batch_size": 32,
  "threads": 2
}
```

### Für starke Hardware (32 GB RAM, RTX 4090)
```json
{
  "gpu_layers": 45,
  "context_size": 8192,
  "batch_size": 512,
  "threads": 16
}
```

---

## 🔐 Sicherheit

### Firewall-Regeln
```powershell
# Erlaube llama-server lokale Verbindungen nur
New-NetFirewallRule -DisplayName "llama-server-local" `
    -Direction Inbound `
    -Program "C:\llama\llama-server.exe" `
    -LocalPort 8080 `
    -Action Allow `
    -RemoteAddress 127.0.0.1
```

### Antivirus-Whitelist
```
Whitelist folgende Ordner/Prozesse:
- C:\llama\
- C:\Program Files\KIFF LangChain Agent\
- llama-server.exe
- python.exe
```

---

## 📈 Versionsverwaltung

### Release-Workflow
```powershell
# 1. Version erhöhen
$version = "1.0.1"

# 2. Build
python build_kiff_exe.py

# 3. Test
.\build_dist\dist\KIFF LangChain Agent\start.bat

# 4. Package
Compress-Archive -Path "deploy/*" -DestinationPath "KIFF-LangChain-${version}.zip"

# 5. Release auf GitHub
gh release create "v${version}" "KIFF-LangChain-${version}.zip" \
    --title "KIFF LangChain ${version}" \
    --notes "Release notes here"
```

---

## 🎯 Next Steps

1. **Build durchführen**: `python build_kiff_exe.py`
2. **Testen**: `start.bat` ausführen
3. **Installer erstellen** (optional): NSIS verwenden
4. **Distribution**: EXE hochladen oder verteilen
5. **Feedback sammeln** und iterieren

---

**Support**: GitHub Issues - https://github.com/artqcid/ai-projects/issues
