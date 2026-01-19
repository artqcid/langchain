# KIFF AI - GitHub Setup Anleitung

## ✅ Status: Alle Projekte auf Branch "main"

- **langchain** (wird zu kiff-ai): main ✅
- **backend**: main ✅
- **frontend**: main ✅

## Ziel-Struktur auf GitHub

```
github.com/YOUR_USERNAME/
├── kiff-ai-backend          # FastAPI Backend (Python)
├── kiff-ai-frontend         # Vue Frontend (TypeScript)
└── kiff-ai                  # Übergeordneter Dev-Workspace (mit Submodules)
```

---

## 📋 Schritt-für-Schritt Anleitung

### Phase 1: GitHub Repositories erstellen

#### 1.1 Backend-Repository erstellen

1. Gehe zu https://github.com/new
2. **Repository name:** `kiff-ai-backend`
3. **Description:** `FastAPI Backend for KIFF AI Agent with RAG and MCP`
4. **Visibility:** Private (oder Public nach Wunsch)
5. ⚠️ **WICHTIG:** **Keine** README, .gitignore oder Lizenz hinzufügen (leeres Repo)
6. Klicke "Create repository"

#### 1.2 Frontend-Repository erstellen

1. Gehe zu https://github.com/new
2. **Repository name:** `kiff-ai-frontend`
3. **Description:** `Vue 3 TypeScript Frontend for KIFF AI Agent`
4. **Visibility:** Private (oder Public nach Wunsch)
5. ⚠️ **WICHTIG:** **Keine** README, .gitignore oder Lizenz hinzufügen (leeres Repo)
6. Klicke "Create repository"

#### 1.3 Übergeordnetes Dev-Repository erstellen

1. Gehe zu https://github.com/new
2. **Repository name:** `kiff-ai`
3. **Description:** `KIFF AI Development Workspace with Backend and Frontend`
4. **Visibility:** Private (oder Public nach Wunsch)
5. ⚠️ **WICHTIG:** **Keine** README, .gitignore oder Lizenz hinzufügen (leeres Repo)
6. Klicke "Create repository"

---

### Phase 2: Lokale Repositories mit GitHub verbinden und pushen

#### 2.1 Backend pushen

```powershell
cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects\langchain\backend

# Remote hinzufügen (ersetze YOUR_USERNAME mit deinem GitHub-Namen)
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-backend.git

# Branch als main setzen (falls nicht schon)
git branch -M main

# Pushen
git push -u origin main
```

✅ **Prüfung:** Gehe zu `https://github.com/YOUR_USERNAME/kiff-ai-backend` - du solltest alle Backend-Dateien sehen.

#### 2.2 Frontend pushen

```powershell
cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects\langchain\frontend

# Remote hinzufügen
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-frontend.git

# Branch als main setzen
git branch -M main

# Pushen
git push -u origin main
```

✅ **Prüfung:** Gehe zu `https://github.com/YOUR_USERNAME/kiff-ai-frontend` - du solltest alle Frontend-Dateien sehen.

---

### Phase 3: Übergeordneten Dev-Workspace erstellen

#### 3.1 Neues Verzeichnis für kiff-ai erstellen

```powershell
cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects

# Neues Verzeichnis erstellen
New-Item -ItemType Directory -Path kiff-ai
cd kiff-ai

# Git initialisieren
git init
git branch -M main
```

#### 3.2 Backend und Frontend als Submodules hinzufügen

```powershell
# Backend als Submodule hinzufügen
git submodule add https://github.com/YOUR_USERNAME/kiff-ai-backend.git backend

# Frontend als Submodule hinzufügen
git submodule add https://github.com/YOUR_USERNAME/kiff-ai-frontend.git frontend

# Prüfen
git status
```

Du solltest sehen:
```
new file:   .gitmodules
new file:   backend
new file:   frontend
```

#### 3.3 Workspace-Dateien und Dokumentation kopieren

```powershell
# Workspace-Datei kopieren und umbenennen
Copy-Item ..\langchain\kiff-ai-dev.code-workspace .\kiff-ai.code-workspace

# Docker Compose kopieren
Copy-Item ..\langchain\docker-compose.example.yml .\docker-compose.yml

# Dokumentation kopieren
Copy-Item ..\langchain\DEPLOYMENT_ARCHITECTURE.md .
Copy-Item ..\langchain\WORKSPACE_SETUP.md .

# README erstellen (siehe unten)
```

#### 3.4 README.md für kiff-ai erstellen

Erstelle `README.md` mit folgendem Inhalt:

```markdown
# KIFF AI Development Workspace

Übergeordneter Workspace für die KIFF AI Entwicklung mit Backend und Frontend als Git Submodules.

## Struktur

```
kiff-ai/
├── backend/          # Submodule: kiff-ai-backend (FastAPI)
├── frontend/         # Submodule: kiff-ai-frontend (Vue 3)
├── kiff-ai.code-workspace
└── docker-compose.yml
```

## Quick Start

### 1. Repository klonen (mit Submodules)

\`\`\`bash
git clone --recursive https://github.com/YOUR_USERNAME/kiff-ai.git
cd kiff-ai
\`\`\`

Falls schon geklont, Submodules initialisieren:
\`\`\`bash
git submodule update --init --recursive
\`\`\`

### 2. VS Code Workspace öffnen

\`\`\`bash
code kiff-ai.code-workspace
\`\`\`

### 3. Development starten

**Backend:**
\`\`\`bash
cd backend/api
uvicorn main:app --reload --host 0.0.0.0 --port 8000
\`\`\`

**Frontend:**
\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`

**Docker (alle Services):**
\`\`\`bash
docker-compose up --build
\`\`\`

## Submodules aktualisieren

\`\`\`bash
# Alle Submodules auf neuesten Stand
git submodule update --remote

# Oder einzeln
cd backend
git pull origin main

cd ../frontend
git pull origin main
\`\`\`

## Links

- [Backend](https://github.com/YOUR_USERNAME/kiff-ai-backend)
- [Frontend](https://github.com/YOUR_USERNAME/kiff-ai-frontend)
```

#### 3.5 Committen und pushen

```powershell
# Alle Dateien hinzufügen
git add .

# Committen
git commit -m "Initial kiff-ai workspace with backend and frontend submodules"

# Remote hinzufügen
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai.git

# Pushen
git push -u origin main
```

✅ **Prüfung:** Gehe zu `https://github.com/YOUR_USERNAME/kiff-ai` - du solltest die Workspace-Struktur mit Links zu den Submodules sehen.

---

### Phase 4: Altes langchain-Verzeichnis aufräumen (optional)

```powershell
# Zurück zum langchain-Verzeichnis
cd C:\Users\marku\Documents\GitHub\artqcid\ai-projects\langchain

# Optional: Umbenennen als Backup
cd ..
Rename-Item langchain langchain-backup

# Oder: Komplett löschen (Vorsicht!)
# Remove-Item -Recurse -Force langchain
```

**Hinweis:** Backend und Frontend sind jetzt auf GitHub gesichert, du kannst das alte Verzeichnis entfernen.

---

## ✨ Fertig! Du hast jetzt:

✅ **3 separate GitHub-Repositories:**
- `kiff-ai-backend` - Backend-Code
- `kiff-ai-frontend` - Frontend-Code
- `kiff-ai` - Dev-Workspace mit Submodules

✅ **VS Code Workspaces:**
- `kiff-ai/kiff-ai.code-workspace` - Beide Projekte gleichzeitig
- `backend/kiff-ai-backend.code-workspace` - Nur Backend
- `frontend/kiff-ai-frontend.code-workspace` - Nur Frontend

✅ **Saubere Struktur:**
- Jedes Projekt hat eigene Git-Historie
- Unabhängige Entwicklung möglich
- Einfaches Deployment via Docker

---

## 🔄 Workflow ab jetzt

### Neues System klonen:
```bash
git clone --recursive https://github.com/YOUR_USERNAME/kiff-ai.git
cd kiff-ai
code kiff-ai.code-workspace
```

### Backend-Änderungen:
```bash
cd backend
# Änderungen machen
git add .
git commit -m "Update backend"
git push

# Im kiff-ai Workspace Submodule-Pointer aktualisieren
cd ..
git add backend
git commit -m "Update backend submodule"
git push
```

### Frontend-Änderungen:
```bash
cd frontend
# Änderungen machen
git add .
git commit -m "Update frontend"
git push

# Im kiff-ai Workspace Submodule-Pointer aktualisieren
cd ..
git add frontend
git commit -m "Update frontend submodule"
git push
```

---

## 🆘 Troubleshooting

**Submodule zeigt "modified" in Git:**
```bash
# Im kiff-ai Verzeichnis
git submodule update --remote
git add backend frontend
git commit -m "Update submodules"
```

**Submodule leer nach Klonen:**
```bash
git submodule update --init --recursive
```

**Alten Remote löschen (falls nötig):**
```bash
cd backend  # oder frontend
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-backend.git
```
