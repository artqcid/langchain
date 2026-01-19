# KIFF AI - Workspace Reorganisation

## Aktueller Zustand

```
langchain/                           # Hauptprojekt (Git-Repo)
├── backend/                         # Separates Git-Repo (lokal)
│   ├── .git/
│   └── kiff-ai-backend.code-workspace
├── frontend/                        # Separates Git-Repo (lokal)
│   ├── .git/
│   └── kiff-ai-frontend.code-workspace
└── kiff-ai-dev.code-workspace       # Multi-Root Workspace
```

**Problem:** Backend und Frontend sind Git-Repos INNERHALB von langchain, aber sollten unabhängig sein.

## Ziel-Struktur

```
kiff-ai/                             # Neuer übergeordneter Workspace (Git)
├── .git/                            # Git für den Workspace selbst
├── kiff-ai.code-workspace           # Multi-Root Workspace
├── backend/                         # Git Submodule → kiff-ai-backend
├── frontend/                        # Git Submodule → kiff-ai-frontend
├── docker-compose.yml
└── README.md
```

Separate Entwicklungs-Workspaces:
- `backend/kiff-ai-backend.code-workspace` - Nur Backend
- `frontend/kiff-ai-frontend.code-workspace` - Nur Frontend

## Nächste Schritte

### Phase 1: Remote Repositories erstellen

1. **Auf GitHub zwei neue Repositories erstellen:**
   - `kiff-ai-backend` (privat oder public)
   - `kiff-ai-frontend` (privat oder public)

2. **Backend pushen:**
   ```powershell
   cd backend
   git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-backend.git
   git push -u origin main
   cd ..
   ```

3. **Frontend pushen:**
   ```powershell
   cd frontend
   git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-frontend.git
   git push -u origin main
   cd ..
   ```

### Phase 2: Übergeordneten Workspace erstellen

4. **Neues Verzeichnis für übergeordneten Workspace:**
   ```powershell
   cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects
   mkdir kiff-ai
   cd kiff-ai
   git init
   ```

5. **Backend und Frontend als Submodules hinzufügen:**
   ```powershell
   git submodule add https://github.com/YOUR_USERNAME/kiff-ai-backend.git backend
   git submodule add https://github.com/YOUR_USERNAME/kiff-ai-frontend.git frontend
   ```

6. **Workspace-Datei und Config kopieren:**
   ```powershell
   # Kopiere von langchain/kiff-ai-dev.code-workspace
   # nach kiff-ai/kiff-ai.code-workspace
   # und passe Pfade an
   ```

7. **Docker Compose und Docs hinzufügen:**
   ```powershell
   # Kopiere docker-compose.example.yml, DEPLOYMENT_ARCHITECTURE.md etc.
   git add .
   git commit -m "Initial kiff-ai workspace setup"
   ```

8. **Optional: Workspace-Repo auf GitHub pushen:**
   ```powershell
   # Erstelle GitHub-Repo: kiff-ai
   git remote add origin https://github.com/YOUR_USERNAME/kiff-ai.git
   git push -u origin main
   ```

### Phase 3: VS Code Workspaces nutzen

**Einzelne Projekte öffnen:**
- Backend: `File → Open Workspace from File... → backend/kiff-ai-backend.code-workspace`
- Frontend: `File → Open Workspace from File... → frontend/kiff-ai-frontend.code-workspace`

**Beide gleichzeitig (Multi-Root):**
- `File → Open Workspace from File... → kiff-ai/kiff-ai.code-workspace`

## Vereinfachte Alternative (jetzt sofort nutzbar)

Falls du die Submodule-Struktur erst später machen willst:

### Sofort verfügbar:

1. **Backend solo entwickeln:**
   ```powershell
   code backend/kiff-ai-backend.code-workspace
   ```

2. **Frontend solo entwickeln:**
   ```powershell
   code frontend/kiff-ai-frontend.code-workspace
   ```

3. **Beide gleichzeitig (aktueller langchain-Workspace):**
   ```powershell
   code kiff-ai-dev.code-workspace
   ```

Der `kiff-ai-dev.code-workspace` zeigt beide Projekte als separate Ordner in der Sidebar:
- 🔧 Backend (FastAPI)
- 🎨 Frontend (Vue)
- 📦 Root (Config & Docs)

## Empfehlung

**Kurzfristig (jetzt):**
- Nutze `kiff-ai-dev.code-workspace` für gleichzeitige Entwicklung
- Nutze einzelne `.code-workspace`-Dateien für fokussierte Arbeit

**Mittelfristig (nach GitHub-Push):**
- Erstelle übergeordneten `kiff-ai`-Workspace mit Submodules
- Migriere dorthin für saubere Struktur

## Aktuelle Workspaces

✅ Erstellt und sofort nutzbar:

1. **Backend-Workspace:**
   - `backend/kiff-ai-backend.code-workspace`
   - Fokus: Python, FastAPI, Backend-Entwicklung

2. **Frontend-Workspace:**
   - `frontend/kiff-ai-frontend.code-workspace`
   - Fokus: TypeScript, Vue, Frontend-Entwicklung

3. **Multi-Root Development Workspace:**
   - `kiff-ai-dev.code-workspace`
   - Beide Projekte gleichzeitig
   - Vorkonfigurierte Launch-Configs für Backend + Frontend
