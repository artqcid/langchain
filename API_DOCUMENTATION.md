# KIFF API Documentation

## Übersicht

Die KIFF LangChain Agent API ist eine REST-API mit FastAPI, die das bestehende Python-Backend (LLM, MCP, RAG) über standardisierte HTTP-Endpunkte verfügbar macht.

## Architektur

```
langchain/
├── backend/              # Neues API-Backend
│   ├── api/             # FastAPI Anwendung
│   │   ├── main.py      # Hauptapplikation
│   │   └── v1/          # API Version 1
│   │       ├── models.py    # Pydantic Models
│   │       ├── health.py    # Health Endpunkte
│   │       ├── config.py    # Konfiguration
│   │       ├── chat.py      # Chat Endpunkte
│   │       └── documents.py # Dokument-Verwaltung
│   ├── core/            # Business-Logik
│   └── adapters/        # Externe Services (LLM, MCP, Qdrant)
├── src/                 # Bestehende Python-Module
├── frontend/            # Vue.js SPA (als Git-Submodul)
└── streamlit_app_kiff.py  # Legacy UI (wird später entfernt)
```

## API Starten

### Entwicklung

```powershell
# Virtuelle Umgebung aktivieren
.\venv\Scripts\Activate.ps1

# Dependencies installieren
pip install -r requirements_kiff.txt

# API Server starten
cd backend/api
python main.py

# Oder mit uvicorn direkt:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Die API ist dann verfügbar unter:
- **API:** http://localhost:8000
- **Swagger Docs:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **OpenAPI JSON:** http://localhost:8000/api/v1/openapi.json

## API Endpunkte

### Health & Status

#### `GET /api/v1/health`
Einfacher Health Check

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-01-19T10:00:00",
  "services": [
    {
      "name": "api",
      "status": "healthy",
      "message": "API is running"
    }
  ]
}
```

#### `GET /api/v1/status`
Detaillierter Status aller Services

**Response:**
```json
{
  "api_version": "1.0.0",
  "backend_running": true,
  "llm_server_running": true,
  "mcp_server_running": false,
  "services": [...]
}
```

### Configuration

#### `GET /api/v1/config/models`
Liste aller verfügbaren Modelle

**Response:**
```json
[
  {
    "name": "llama-3-8b",
    "display_name": "Llama 3 8B",
    "path": "/models/llama3-8b.gguf",
    "context_length": 8192,
    "parameters": {...}
  }
]
```

#### `GET /api/v1/config/profiles`
Liste aller Agent-Profile

**Response:**
```json
[
  {
    "name": "default",
    "display_name": "Standard Agent",
    "description": "Allzweck-Assistent",
    "system_prompt": "...",
    "parameters": {...}
  }
]
```

#### `GET /api/v1/config/current`
Aktuelle Konfiguration

**Response:**
```json
{
  "model": "llama-3-8b",
  "profile": "default",
  "server": {
    "llama_server_url": "http://localhost:8080",
    "mcp_server_url": "http://localhost:3000",
    "timeout": 60
  }
}
```

### Chat

#### `POST /api/v1/chat/messages`
Nachricht senden und Antwort erhalten

**Request:**
```json
{
  "message": "Hallo, wie geht es dir?",
  "session_id": "optional-session-id",
  "profile": "default",
  "model": "llama-3-8b",
  "temperature": 0.7,
  "max_tokens": 512
}
```

**Response:**
```json
{
  "message": "Hallo! Mir geht es gut...",
  "session_id": "abc-123",
  "model": "llama-3-8b",
  "profile": "default",
  "timestamp": "2026-01-19T10:05:00",
  "metadata": {
    "message_count": 2
  }
}
```

#### `GET /api/v1/chat/sessions`
Liste aller Chat-Sessions

**Response:**
```json
{
  "sessions": [
    {
      "session_id": "default",
      "messages": [...],
      "created_at": "2026-01-19T09:00:00",
      "updated_at": "2026-01-19T10:05:00"
    }
  ],
  "total": 1
}
```

#### `DELETE /api/v1/chat/sessions/{session_id}`
Chat-Session löschen

#### `DELETE /api/v1/chat/sessions`
Alle Chat-Sessions löschen

### Documents

#### `GET /api/v1/documents`
Liste aller Dokumente

**Response:**
```json
{
  "documents": [
    {
      "id": "abc123",
      "filename": "example.pdf",
      "path": "./documents/input/example.pdf",
      "size": 12345,
      "mime_type": "application/pdf",
      "uploaded_at": "2026-01-19T09:00:00",
      "metadata": {}
    }
  ],
  "total": 1
}
```

#### `POST /api/v1/documents`
Dokument hochladen

**Request:** Multipart form-data mit file

**Response:**
```json
{
  "id": "abc123",
  "filename": "example.pdf",
  "message": "Document 'example.pdf' uploaded successfully"
}
```

#### `GET /api/v1/documents/{document_id}`
Dokument-Info abrufen

#### `DELETE /api/v1/documents/{document_id}`
Dokument löschen

## Vue Frontend Integration

### Als Git-Submodul einrichten

```powershell
# Vue-Frontend-Repo als Submodul hinzufügen
git submodule add <vue-repo-url> frontend

# Submodul initialisieren
git submodule init
git submodule update
```

### Vue Dev-Setup

Im Frontend-Verzeichnis (`frontend/`):

```javascript
// vite.config.js
export default {
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
}
```

### API-Client generieren

```bash
# OpenAPI TypeScript Client generieren
npm install @openapitools/openapi-generator-cli -D

# Client aus OpenAPI-Schema generieren
npx openapi-generator-cli generate \
  -i http://localhost:8000/api/v1/openapi.json \
  -g typescript-fetch \
  -o src/api/generated
```

## Deployment

### Docker-Compose

```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - LLAMA_SERVER_URL=http://llama:8080
    depends_on:
      - llama
  
  llama:
    # llama.cpp Server
    ...
```

### Gratis Cloud (Cloud Run + Qdrant Cloud)

1. Backend-Image bauen und zu Container Registry pushen
2. Cloud Run Service erstellen mit dem Image
3. Qdrant Cloud Free-Tier Cluster anlegen
4. Umgebungsvariablen für Qdrant-URL und API-Key setzen

## CORS-Konfiguration

In `backend/api/main.py` sind bereits CORS-Origins für Vue-Dev-Server konfiguriert:

```python
allow_origins=["http://localhost:5173", "http://localhost:3000"]
```

Für Produktion: Exakte Origins angeben oder eigene Domain hinzufügen.

## Nächste Schritte

1. ✅ FastAPI-Backend mit Kern-Endpunkten
2. ✅ Pydantic-Models für Validierung
3. ✅ Health, Config, Chat, Documents Endpunkte
4. 🔄 Vue-Frontend als Submodul einrichten
5. ⏳ RAG-Endpunkte implementieren (Qdrant-Integration)
6. ⏳ MCP/Web-Context-Endpunkte
7. ⏳ Authentifizierung (API-Key/JWT)
8. ⏳ Testing & CI/CD

## Support & Troubleshooting

### Server startet nicht
- Python-Dependencies installiert? `pip install -r requirements_kiff.txt`
- Port 8000 belegt? Anderen Port nutzen: `uvicorn main:app --port 8001`

### LLM-Server nicht erreichbar
- Llama.cpp-Server läuft? Teste: `curl http://localhost:8080/health`
- Server-URL korrekt? Prüfe `config/servers_kiff.json`

### CORS-Fehler im Frontend
- Vue-Dev-Server-Origin in `main.py` hinzugefügt?
- Browser-Cache löschen und neu laden

## Lizenz

[Bestehende Projektlizenz]
