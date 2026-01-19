# KIFF AI - Deployment Architecture

## Übersicht

Das KIFF AI Projekt ist jetzt in drei separate Repositories aufgeteilt:

```
kiff-deployment/              # Übergeordnetes Deployment-Repo
├── backend/                  # Git Submodule: kiff-ai-backend
├── frontend/                 # Git Submodule: kiff-ai-frontend
├── docker-compose.yml        # Service-Orchestrierung
└── README.md
```

## Repositories

### 1. kiff-ai-backend
**FastAPI Backend mit RAG, MCP und LLM-Orchestrierung**

Funktionen:
- REST API (OpenAPI/Swagger)
- Chat mit llama.cpp
- RAG mit Qdrant
- MCP-Integration für Web-Kontext
- Dokumentenverwaltung

Repository bereit für: `https://github.com/YOUR_USERNAME/kiff-ai-backend.git`

### 2. kiff-ai-frontend
**Vue 3 + TypeScript SPA**

Funktionen:
- Chat-Interface
- Dokumenten-Upload
- RAG-Konfiguration
- Einstellungen

Repository bereit für: `https://github.com/YOUR_USERNAME/kiff-ai-frontend.git`

### 3. kiff-deployment (noch zu erstellen)
**Docker Compose Deployment**

Services:
- Qdrant (Vector DB)
- Backend (FastAPI)
- Frontend (Vue + nginx)

## Aktueller Status

✅ Backend-Repo initialisiert (`backend/`)
✅ Frontend-Repo initialisiert (`frontend/`)
✅ Dockerfiles für beide Services erstellt
✅ Docker-Compose Beispiel erstellt
✅ Dokumentation aktualisiert

## Nächste Schritte

1. **GitHub Repositories erstellen:**
   - `kiff-ai-backend`
   - `kiff-ai-frontend`
   - `kiff-deployment` (optional)

2. **Repositories pushen:**
   ```bash
   # Backend
   cd backend
   git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-backend.git
   git push -u origin main

   # Frontend
   cd ../frontend
   git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-frontend.git
   git push -u origin main
   ```

3. **Deployment-Repo erstellen (optional):**
   ```bash
   mkdir kiff-deployment
   cd kiff-deployment
   git init
   git submodule add https://github.com/YOUR_USERNAME/kiff-ai-backend.git backend
   git submodule add https://github.com/YOUR_USERNAME/kiff-ai-frontend.git frontend
   # docker-compose.yml hinzufügen
   git add .
   git commit -m "Initial deployment setup"
   ```

## Docker Deployment

Lokal testen:
```bash
docker-compose -f docker-compose.example.yml up --build
```

Online deployen (z.B. Google Cloud Run):
- Backend und Frontend jeweils als separate Services
- Qdrant Cloud für Vector DB nutzen

## Entwicklung

**Aktuelles Setup (ohne Submodules):**
- Backend: http://localhost:8000
- Frontend: http://localhost:5173
- Beide laufen lokal im `langchain` Projekt

**Nach Submodule-Setup:**
- Entwicklung jeweils in den eigenen Repos
- Deployment-Repo nur für Production/Staging

## Siehe auch

- [SUBMODULE_SETUP.md](SUBMODULE_SETUP.md) - Detaillierte Submodule-Anleitung
- [backend/README.md](backend/README.md) - Backend-Dokumentation
- [frontend/README.md](frontend/README.md) - Frontend-Dokumentation
