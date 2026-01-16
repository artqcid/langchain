# 🚀 KIFF LangChain Windows Deployment

## ⚡ Schnellstart zum EXE-Build

### 1️⃣ Build durchführen (1-2 Minuten)
```bash
# Option A: Einfach
build.bat

# Option B: Manuell
.\venv\Scripts\Activate.ps1
python build_kiff_exe.py
```

**Ergebnis:** `build_dist/dist/KIFF LangChain Agent/`

---

## 📦 Deployment-Dateien

Nach dem Build sind folgende Dateien im `deploy/`-Ordner:

| Datei | Beschreibung | Größe |
|-------|-------------|-------|
| **KIFF LangChain Agent/** | Standalone EXE | ~200 MB |
| **deployment_config.json** | Deployment-Konfiguration | <1 MB |
| **BUILD_MANIFEST.json** | Build-Informationen | <1 MB |
| **DEPLOYMENT_README.md** | Benutzer-Dokumentation | <1 MB |

---

## 🎯 Deployment-Optionen

### Option A: Portable Variante (Einfach)
```powershell
# Zip-Datei erstellen
Compress-Archive -Path "build_dist/dist" -DestinationPath "deploy/KIFF-portable.zip"

# Distribution: Upload zu Cloud/Share und Link teilen
```

**Vorteile:**
- ✅ Keine Installation nötig
- ✅ USB-Stick portable
- ✅ Kein Admin erforderlich
- ✅ Schnell

### Option B: Installer (Professionell)
```powershell
# 1. NSIS installieren (einmalig)
# https://nsis.sourceforge.io/

# 2. Installer erstellen
makensis "build_dist\specs\KIFF_installer.nsi"

# Ergebnis: deploy/KIFF-LangChain-1.0.0-Setup.exe
```

**Vorteile:**
- ✅ Start-Menu Einträge
- ✅ Add/Remove Programs
- ✅ Desktop-Shortcut
- ✅ Uninstaller
- ✅ Professional

---

## 🔧 Systemanforderungen

| Komponente | Anforderung |
|-----------|------------|
| **OS** | Windows 10/11 (64-bit) |
| **RAM** | 8+ GB |
| **Festplatte** | 20+ GB |
| **Python** | Inkludiert (nicht nötig) |
| **GPU** | Optional (NVIDIA CUDA) |

---

## 📋 Was ist in der EXE?

```
KIFF LangChain Agent.exe
├── Python Runtime (venv)
├── Alle Python-Pakete:
│   ├── streamlit 1.53.0
│   ├── langchain 1.2.4
│   ├── requests 2.32.5
│   ├── pandas 2.3.3
│   └── ... (20+ weitere)
├── Config-Dateien (config/)
├── Scripts (scripts/)
└── Template-Ordner (documents/)

NICHT enthalten (Benutzer muss installieren):
├── llama-server.exe → C:\llama\
└── Modell-Dateien → D:\AI-Models\
```

---

## 🚀 Für Endbenutzer

### Installation: Portable Variante
```
1. KIFF-portable.zip herunterladen
2. Entpacken
3. KIFF LangChain Agent/ öffnen
4. start.bat doppelklicken
5. Browser öffnet sich auf http://localhost:8501
```

### Installation: Mit Installer
```
1. KIFF-LangChain-1.0.0-Setup.exe herunterladen
2. Installer ausführen (Admin-Rechte nötig)
3. Wizard durchlaufen
4. Automatischer Start nach Installation
```

---

## 🔄 Update-Prozess

### Automatische Updates
```powershell
# Update-Checker starten (in der App)
python auto_updater.py

# Überprüft GitHub auf neue Versionen
# Bei Update verfügbar: Download + Installation
```

### Manuelles Update
```powershell
# 1. Neue Version bauen
python build_kiff_exe.py

# 2. Setup.exe erstellen
makensis "build_dist\specs\KIFF_installer.nsi"

# 3. Auf GitHub hochladen
gh release create "v1.0.1" "deploy/KIFF-LangChain-1.0.1-Setup.exe"

# 4. Benutzer können mit auto_updater.py aktualisieren
```

---

## 🛠️ Troubleshooting Build

### "PyInstaller nicht gefunden"
```powershell
.\venv\Scripts\Activate.ps1
pip install pyinstaller
```

### "Build fehlgeschlagen"
```powershell
# Logs überprüfen
Get-Content "build_dist\build\*.log"

# Cleanup und neuer Versuch
Remove-Item -Path "build_dist" -Recurse
python build_kiff_exe.py
```

### "Zu groß für Distribution"
```powershell
# PyInstaller Optionen optimieren:
# - --onefile statt --onedir (größer, aber 1 Datei)
# - Pyarmor für Obfuskation
# - UPX für Kompression
```

---

## 📊 Build-Größen

| Option | Größe | Bemerkungen |
|--------|-------|-----------|
| Standalone Folder | ~200-300 MB | Mit allen DLLs |
| ZIP-Package | ~80-120 MB | Komprimiert |
| Setup.exe | ~100-150 MB | Mit Installer |

**Hinweis:** Modell-Dateien (3-5 GB) werden NICHT mitgepackt

---

## 🔐 Code-Signing (Optional)

Für vertraulichere Distributionen:

```powershell
# EXE signieren mit Zertifikat
$cert = Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert
Set-AuthenticodeSignature `
    -FilePath "deploy\KIFF-LangChain-1.0.0-Setup.exe" `
    -Certificate $cert[0] `
    -TimestampServer "http://timestamp.comodoca.com/authenticode"
```

---

## 📚 Weitere Ressourcen

- [PyInstaller Docs](https://pyinstaller.org/)
- [NSIS Docs](https://nsis.sourceforge.io/Docs/)
- [Streamlit Production Guide](https://docs.streamlit.io/deploy/streamlit-community-cloud)

---

## 🎯 Checkliste vor Release

- [ ] Build erfolgreich (`build_kiff_exe.py`)
- [ ] EXE getestet (start.bat)
- [ ] Dokumentation aktualisiert
- [ ] Version erhöht
- [ ] Installer erstellt (optional)
- [ ] GitHub Release vorbereitet
- [ ] Download-Link getestet

---

**Viel Erfolg mit dem Deployment! 🚀**

Support: Erstelle ein Issue auf GitHub
