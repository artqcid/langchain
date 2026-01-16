# 🎯 VS Code Tasks für KIFF LangChain

## 📋 Verfügbare Tasks

Alle Tasks können über `Ctrl+Shift+B` (Build) oder `Ctrl+Shift+D` (Debuggen) aufgerufen werden.

---

## 🏗️ Build-Tasks

### 1. **Build Windows EXE** 🚀
- **Shortcut**: `Ctrl+Shift+B` → "Build Windows EXE"
- **Aktion**: Erstellt standalone EXE mit PyInstaller
- **Dauer**: 5-10 Minuten (erste Ausführung länger)
- **Output**: `build_dist/dist/KIFF LangChain Agent/KIFF LangChain Agent.exe`

```
Task: simple_build.py ausführen
- Cleanup alte Builds
- Setup Verzeichnisse
- PyInstaller Kompilierung
- Ressourcen kopieren (config/, scripts/, documents/)
- Launcher erstellen
```

---

### 2. **Start Portable EXE** ▶️
- **Shortcut**: `Ctrl+Shift+B` → "Start Portable EXE"
- **Aktion**: Startet die gebaute EXE zum Testen
- **Abhängigkeit**: Benötigt "Build Windows EXE"
- **Ergebnis**: EXE läuft, Streamlit UI öffnet sich

```
Task: Startet build_dist/dist/KIFF LangChain Agent/start.bat
- Aktiviert venv automatisch
- Startet Streamlit App
- Öffnet Browser auf http://localhost:8501
```

---

### 3. **Create ZIP Package** 📦
- **Shortcut**: `Ctrl+Shift+B` → "Create ZIP Package"
- **Aktion**: Packt EXE als portable ZIP für Distribution
- **Ausgabe**: `deploy/KIFF-LangChain-portable.zip` (~80-120 MB)
- **Abhängigkeit**: Benötigt "Build Windows EXE"

```
Task: Compress-Archive erstellen
- Komprimiert build_dist/dist
- Speichert unter deploy/
- Ready for distribution!
```

---

### 4. **Create NSIS Installer** 💾
- **Shortcut**: `Ctrl+Shift+B` → "Create NSIS Installer"
- **Aktion**: Erstellt professionellen Windows Installer (.exe Setup)
- **Ausgabe**: `deploy/KIFF-LangChain-1.0.0-Setup.exe` (~100-150 MB)
- **Abhängigkeit**: NSIS installiert, benötigt "Build Windows EXE"
- **Voraussetzung**: NSIS von https://nsis.sourceforge.io/

```
Task: makensis ausführen
- NSIS compiliert Installer-Script
- Setup mit Installation wizard
- Add/Remove Programs Integration
- Desktop-Shortcut
```

**Installation NSIS:**
```powershell
# Download: https://nsis.sourceforge.io/Download
# Oder via Winget:
winget install NSIS
```

---

### 5. **Build EXE + Package** ⚡
- **Shortcut**: `Ctrl+Shift+B` → "Build EXE + Package"
- **Aktion**: Kompletter Workflow - Build + ZIP erstellen
- **Dauer**: ~5-15 Minuten
- **Output**: EXE + ZIP fertig für Distribution

```
Task: Kompletter Build-Workflow
- Build Windows EXE durchführen
- ZIP-Package erstellen
- Fertig zum Uploaden!
```

---

## 🧪 Test-Tasks

### 6. **Test Diagnostics** 🔍
- **Shortcut**: `Ctrl+Shift+D` → "Test Diagnostics"
- **Aktion**: Überprüft Systemkonfiguration
- **Überprüft**:
  - Python-Umgebung
  - Installierte Pakete
  - llama-server Installation
  - Modell-Dateien
  - Port-Verfügbarkeit

```
Task: diagnose_kiff.ps1 ausführen
- Vollständige System-Diagnose
- Zeigt Fehler & Warnungen
- Hilft bei Troubleshooting
```

---

## 🎮 Development-Tasks

### 7. **Start KIFF Streamlit App** (Default)
- **Shortcut**: `Ctrl+Shift+B` → Standard
- **Aktion**: Startet Streamlit App für Development
- **Background**: Läuft im Hintergrund
- **UI**: http://localhost:8501

---

### 8. **Install Dependencies** 📥
- **Aktion**: Installiert Python-Pakete aus requirements_kiff.txt
- **Nutzen**: Wenn neue Dependencies hinzugefügt werden

---

### 9. **Create Document Folders** 📁
- **Aktion**: Erstellt documents/input und documents/output
- **Nutzen**: Bei Setup

---

## 🚀 Häufige Workflows

### Workflow 1: Development
```
1. Start KIFF Streamlit App (Ctrl+Shift+B)
2. Browser auf http://localhost:8501
3. Entwickle Features
4. Test Diagnostics (Ctrl+Shift+D) falls Fehler
```

### Workflow 2: Production Build
```
1. Build Windows EXE (Ctrl+Shift+B)
   └─ Lädt simple_build.py
   
2. Start Portable EXE (Ctrl+Shift+B)
   └─ Test durchführen
   
3. Create ZIP Package (Ctrl+Shift+B)
   └─ deploy/KIFF-LangChain-portable.zip
   
4. Distribution:
   └─ Upload zu GitHub/Cloud/Share
```

### Workflow 3: Professional Release
```
1. Build EXE + Package (Ctrl+Shift+B)
   └─ Alles in einem!
   
2. Create NSIS Installer (Ctrl+Shift+B)
   └─ deploy/KIFF-LangChain-1.0.0-Setup.exe
   
3. GitHub Release erstellen
   └─ Beide Versionen uploaden
```

### Workflow 4: Troubleshooting
```
1. Test Diagnostics (Ctrl+Shift+D)
   └─ Überprüft alles
   
2. Falls Fehler:
   └─ Create Document Folders
   └─ Install Dependencies
   └─ Start Streamlit App
```

---

## 📊 Task-Abhängigkeiten

```
Build Windows EXE (base)
    ├── Start Portable EXE (depends)
    ├── Create ZIP Package (depends)
    └── Create NSIS Installer (depends)

Build EXE + Package (standalone)
    └─ Kombiniert Build + ZIP

Test Diagnostics (independent)
Install Dependencies (independent)
Start Streamlit App (independent)
```

---

## 🎯 Keyboard Shortcuts

| Shortcut | Aktion |
|----------|--------|
| `Ctrl+Shift+B` | Build-Task Menü öffnen |
| `Ctrl+Shift+D` | Debug-Task Menü öffnen |
| `Ctrl+Shift+P` | Command Palette → "Tasks: Run Task" |

---

## 💡 Pro-Tipps

### Tip 1: Schnell bauen
```
Ctrl+Shift+B → "Build EXE + Package"
= Alles in einem Schritt!
```

### Tip 2: Fehlersuche
```
Ctrl+Shift+D → "Test Diagnostics"
= Komplette System-Überprüfung
```

### Tip 3: Task wiederholen
```
Drücke nach Task-Abschluss nochmal Ctrl+Shift+B
= Letzte Task wird wiederholt
```

### Tip 4: Im Terminal ausführen
```
Ctrl+` = Terminal öffnen
↑ = Letzten Command wiederholen
```

---

## 🔧 Task-Ausgaben

Alle Tasks zeigen detaillierten Output in separate Terminal-Panels:

- ✅ Green = Erfolg
- ❌ Red = Fehler
- ⚠️ Yellow = Warnung
- ⏳ Processing = In Bearbeitung

---

## 📝 Task-Logs

Logs werden gespeichert in:
- `build_log.txt` - Build-Ausgabe (wenn aktiv)
- `build_dist/build/` - PyInstaller Logs
- Task-Output im VS Code Terminal

---

## 🆘 Troubleshooting Tasks

### "Python not found"
```powershell
# Überprüfe:
python --version
Test-Path ".\venv\Scripts\python.exe"
```

### "NSIS not found"
```powershell
# Installiere NSIS:
winget install NSIS
# Oder: https://nsis.sourceforge.io/Download
```

### "Task fehlgeschlagen"
```powershell
# Führe Diagnostics aus:
Ctrl+Shift+D → "Test Diagnostics"

# Oder manuell:
.\scripts\diagnose_kiff.ps1
```

### "Port 8080/8501 bereits belegt"
```powershell
# Finde & beende Prozess:
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# Oder: Port in Config ändern
```

---

**Viel Spaß mit den Tasks! 🚀**

*Alle Tasks sind in `.vscode/tasks.json` definiert und können angepasst werden.*
