# KIFF Debugging Report - llama.cpp Startup Issues

## Zusammenfassung
Das Hauptproblem war, dass **llama-server nicht im Windows PATH enthalten war**. Das System wusste nicht, wo die Anwendung zu finden ist.

---

## Gefundene Fehler

### 1. **llama-server.exe nicht im PATH** ✅ BEHOBEN
- **Problem**: Das launch-Script rief `llama-server` auf, aber die Anwendung war nicht im System-PATH
- **Standort**: `C:\llama\llama-server.exe` vorhanden
- **Lösung**: Launch-Script aktualisiert für absoluten Pfad

**Änderungen:**
- [scripts/launch_llama_server_kiff.ps1](scripts/launch_llama_server_kiff.ps1#L57) - Absoluter Pfad hinzugefügt
  ```powershell
  $llama_server_path = "C:\llama\llama-server.exe"
  if (-not (Test-Path $llama_server_path)) {
      Write-Host "[KIFF] ERROR: llama-server.exe nicht gefunden..."
      exit 1
  }
  $process = Start-Process -FilePath $llama_server_path ...
  ```

### 2. **Python-Umgebung nicht korrekt aktiviert** ✅ BEHOBEN
- **Problem**: VS Code Tasks liefen nicht in der venv
- **Lösung**: Tasks.json aktualisiert zum Aktivieren der venv

**Änderungen:**
- [.vscode/tasks.json](.vscode/tasks.json#L3) - PowerShell für venv-Aktivierung

### 3. **Abhängigkeiten in falscher Python-Version** ✅ BEHOBEN
- **Problem**: Pakete in Python 3.11 aber System nutzt Python 3.14
- **Lösung**: Alle Pakete in der venv neu installiert

---

## System-Status: ✅ OK

### Diagnostics-Ergebnisse:

```
[1] Python Umgebung
  ✓ Python 3.14.0
  ✓ venv konfiguriert

[2] Erforderliche Pakete
  ✓ streamlit 1.53.0
  ✓ langchain 1.2.4
  ✓ requests 2.32.5
  ✓ pandas 2.3.3
  ✓ openpyxl 3.1.5
  
[3] llama-server
  ✓ Gefunden: C:\llama\llama-server.exe
  ✓ Version: ggml_cuda_init (CUDA Support)
  
[4] AI-Modelle
  ✓ llama2: 3891.95 MB
  ✓ mistral: 4166.07 MB
  
[5] Konfigurationsdateien
  ✓ Alle vorhanden
  
[6] Dokumentordner
  ✓ documents/input
  ✓ documents/output
  
[7] MCP Context Sets
  ✓ C:\mcp\web_context_sets.json
  
[8] Ports
  ✓ Port 8080 (llama-server) frei
  ✓ Port 8501 (streamlit) frei
```

---

## Neue Tools & Scripts

### 📊 diagnose_kiff.ps1
Diagnostics-Script zur Überprüfung des kompletten Systems:
```powershell
.\scripts\diagnose_kiff.ps1
```

Überprüft:
- Python-Umgebung & Pakete
- llama-server Installation
- Modell-Dateien
- Konfigurationsdateien
- Netzwerk-Ports
- MCP-Setup

### 🧪 test_startup_kiff.py
Test-Script für llama.cpp Server-Start:
```bash
python test_startup_kiff.py
```

---

## Aktuelle URLs

| Service | URL | Status |
|---------|-----|--------|
| Streamlit UI | http://localhost:8501 | ✅ Running |
| Streamlit UI (alt) | http://localhost:8502 | ✅ Running |
| llama.cpp Health | http://localhost:8080/health | ✅ OK (200) |
| llama.cpp Completion | http://localhost:8080/completion | ✅ Available |

---

## Verwendete Modelle

- **llama2** (Default): `d:\AI-Models\llama\llama2\llama2_7b_chat_uncensored.Q4_K_M.gguf` - 3.9 GB
- **mistral**: `D:\AI-Models\llama\mistral\mistral-7b-instruct-v0.2.Q4_K_M.gguf` - 4.2 GB

---

## Nächste Schritte

1. **App testen**: Navigiere zu http://localhost:8501
2. **Modell-Wechsel**: Verwende die Streamlit UI um zwischen Modellen zu wechseln
3. **Monitoring**: Nutze `diagnose_kiff.ps1` zur regelmäßigen Überprüfung

---

## Troubleshooting

Falls llama-server nicht startet:
```powershell
# Prüfe ob Port 8080 belegt ist
netstat -ano | findstr :8080

# Manuelle llama-server Test
C:\llama\llama-server.exe --model "d:\AI-Models\llama\llama2\llama2_7b_chat_uncensored.Q4_K_M.gguf" --port 8080

# Prozesse anzeigen
Get-Process | findstr llama
```

Falls Streamlit nicht startet:
```powershell
# Aktiviere venv manuell
.\venv\Scripts\Activate.ps1

# Starte App
streamlit run streamlit_app_kiff.py
```
