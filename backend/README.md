# KIFF Backend API

FastAPI-basiertes REST-Backend für den KIFF LangChain Agent.

## Schnellstart

```powershell
# Virtuelle Umgebung aktivieren
.\venv\Scripts\Activate.ps1

# Dependencies installieren (falls nicht vorhanden)
pip install -r requirements_kiff.txt

# API Server starten
cd backend/api
python main.py
```

API verfügbar unter:
- http://localhost:8000
- Swagger Docs: http://localhost:8000/docs

## Struktur

```
backend/
├── api/              # FastAPI Anwendung
│   ├── main.py       # Haupteinstieg
│   └── v1/           # API Version 1
│       ├── models.py    # Pydantic Models
│       ├── health.py    # Health & Status
│       ├── config.py    # Konfiguration
│       ├── chat.py      # Chat-Funktionen
│       └── documents.py # Dokument-Verwaltung
├── core/             # Business-Logik
└── adapters/         # Externe Services
```

## Hauptfunktionen

- ✅ **Chat API** - Konversation mit LLM
- ✅ **Config API** - Modelle und Profile verwalten
- ✅ **Documents API** - Dokument-Upload/Verwaltung
- ✅ **Health API** - System-Status prüfen
- 🔄 **RAG API** - Retrieval-Augmented Generation (in Planung)
- 🔄 **MCP API** - Model Context Protocol (in Planung)

## Entwicklung

### Lokaler Server mit Auto-Reload

```bash
uvicorn backend.api.main:app --reload --host 0.0.0.0 --port 8000
```

### Tests

```bash
pytest backend/tests/
```

### OpenAPI Schema exportieren

```bash
curl http://localhost:8000/api/v1/openapi.json > openapi.json
```

## Integration mit Frontend

Das Frontend (Vue.js) kommuniziert über diese API:

```typescript
// Beispiel: Chat-Nachricht senden
const response = await fetch('http://localhost:8000/api/v1/chat/messages', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    message: 'Hallo!',
    profile: 'default'
  })
})
```

Siehe [VUE_FRONTEND_SETUP.md](../VUE_FRONTEND_SETUP.md) für Details.

## Dokumentation

- [API_DOCUMENTATION.md](../API_DOCUMENTATION.md) - Vollständige API-Referenz
- [VUE_FRONTEND_SETUP.md](../VUE_FRONTEND_SETUP.md) - Frontend-Integration

## Deployment

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements_kiff.txt .
RUN pip install --no-cache-dir -r requirements_kiff.txt
COPY . .
CMD ["uvicorn", "backend.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Cloud Run

```bash
gcloud run deploy kiff-api \
  --source . \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated
```

## Lizenz

[Bestehende Projektlizenz]
