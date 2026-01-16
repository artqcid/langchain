# 🚀 KIFF LangChain - Quick Start Guide

## Status: ✅ ALLE FEHLER BEHOBEN

### 🎯 Die App startet jetzt automatisch!

---

## Schnellstart (3 Schritte)

### 1️⃣ Virtuelle Umgebung aktivieren
```powershell
cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects\langchain
.\venv\Scripts\Activate.ps1
```

### 2️⃣ App starten
```powershell
streamlit run streamlit_app_kiff.py
```

### 3️⃣ Browser öffnen
```
http://localhost:8501
```

---

## Was wurde repariert?

| Problem | Ursache | Lösung |
|---------|---------|--------|
| ❌ llama-server konnte nicht gestartet werden | llama-server nicht im PATH | Absoluter Pfad zu `C:\llama\llama-server.exe` hinzugefügt |
| ❌ Streamlit nicht erkannt | Falsche Python-Umgebung | Tasks angepasst um venv zu aktivieren |
| ❌ Import-Fehler | Pakete in falscher Python-Version | Alle Pakete in venv neu installiert |

---

## Was ist jetzt verfügbar?

✅ **Streamlit Web-UI** - Chat-Interface mit Modell-Selector  
✅ **llama.cpp Server** - Läuft auf Port 8080  
✅ **MCP Integration** - Context Loading aktiviert  
✅ **Modell-Support** - llama2 & mistral unterstützt  
✅ **File-Upload/Download** - Dokument-Verarbeitung  

---

## Nützliche Befehle

### System diagnostizieren
```powershell
.\scripts\diagnose_kiff.ps1
```

### Server manuell starten
```powershell
.\scripts\launch_llama_server_kiff.ps1 -model_path "d:\AI-Models\llama\llama2\llama2_7b_chat_uncensored.Q4_K_M.gguf" -gpu_layers 28 -context_size 4096
```

### Server testen
```powershell
.\venv\Scripts\Activate.ps1
python test_startup_kiff.py
```

### Prozesse anzeigen
```powershell
Get-Process | findstr llama
```

### Port prüfen
```powershell
netstat -ano | findstr :8080
```

---

## API-Endpoints

| Endpoint | Typ | Beschreibung |
|----------|-----|-------------|
| `http://localhost:8080/health` | GET | Server-Status |
| `http://localhost:8080/completion` | POST | LLM-Completion |
| `http://localhost:8501` | Web | Streamlit UI |

---

## Modelle

| Name | Pfad | Größe | GPU-Layer | Context |
|------|------|-------|-----------|---------|
| **llama2** | `d:\AI-Models\llama\llama2\...Q4_K_M.gguf` | 3.9 GB | 28 | 4096 |
| **mistral** | `D:\AI-Models\llama\mistral\...Q4_K_M.gguf` | 4.2 GB | 24 | 8192 |

---

## Dateistruktur

```
langchain/
├── streamlit_app_kiff.py          # 🎯 Hauptanwendung
├── requirements_kiff.txt           # Abhängigkeiten
├── config/
│   ├── models_kiff.json           # Modell-Konfiguration
│   ├── servers_kiff.json          # Server-Konfiguration
│   └── profiles_kiff.json         # Chat-Profile
├── src/
│   ├── server_manager_kiff.py     # Server-Lifecycle
│   ├── llm/
│   │   └── llama_client_kiff.py   # LLM-Client
│   └── agents/
│       └── profile_agent_kiff.py  # Chat-Agent
├── scripts/
│   ├── launch_llama_server_kiff.ps1   # 🔧 Start-Script (REPARIERT)
│   └── diagnose_kiff.ps1              # 📊 Diagnose-Tool
├── documents/
│   ├── input/                     # Upload-Ordner
│   └── output/                    # Download-Ordner
└── venv/                          # Python Virtual Environment
```

---

## 🆘 Troubleshooting

### Problem: "llama-server not found"
```powershell
# Überprüfe ob llama-server vorhanden ist
Test-Path "C:\llama\llama-server.exe"

# Wenn nicht: Installiere llama.cpp
# https://github.com/ggerganov/llama.cpp/releases
```

### Problem: Port 8080 bereits belegt
```powershell
# Finde Prozess
netstat -ano | findstr :8080

# Beende Prozess (PID ersetzen)
Stop-Process -Id <PID> -Force
```

### Problem: Streamlit nicht erkannt
```powershell
# Stelle sicher, dass venv aktiviert ist
.\venv\Scripts\Activate.ps1
which streamlit  # Should show venv path
```

### Problem: "ModuleNotFoundError"
```powershell
# Installiere Abhängigkeiten neu
.\venv\Scripts\Activate.ps1
pip install -r requirements_kiff.txt
```

---

## 📚 Weitere Ressourcen

- [LangChain Docs](https://python.langchain.com)
- [llama.cpp GitHub](https://github.com/ggerganov/llama.cpp)
- [Streamlit Docs](https://docs.streamlit.io)
- [MCP Specification](https://modelcontextprotocol.io)

---

**Viel Spaß mit der App! 🎉**
