# Git Submodule Setup für KIFF AI

## Status

✅ **Frontend** (`kiff-ai-frontend`) - Separates Git-Repo initialisiert
✅ **Backend** (`kiff-ai-backend`) - Separates Git-Repo initialisiert
✅ Initial commits erstellt
✅ READMEs aktualisiert

## Architektur

Das Projekt folgt einer Submodule-Architektur für saubere Trennung:

```
kiff-deployment/          # Übergeordnetes Deployment-Repo
├── backend/              # Submodule: kiff-ai-backend
├── frontend/             # Submodule: kiff-ai-frontend
└── docker-compose.yml    # Orchestrierung aller Services
```

## Nächste Schritte

### 1. Remote-Repository erstellen (GitHub/GitLab)

### 1. Remote-Repositories erstellen (GitHub/GitLab)

Erstelle zwei neue Repositories auf GitHub:

**Frontend:**
- Name: `kiff-ai-frontend`
- BeschRepositories mit Remote verbinden

**Frontend:**
```powershell
cd frontend
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-frontend.git
git branch -M main
git push -u origin main
```

**Backend:**
```powershell
cd backend
git remote add origin https://github.com/YOUR_USERNAME/kiff-ai-back

**Wichtig:** Beide als **leere Repositories** erstellen (keine README, .gitignore etc.)

### 2. Deployment-Repository erstellen und Submodules hinzufügen

Erstelle ein neues übergeordnetes Repo für Deployment:

```powershell
# Neues Verzeichnis erstellen
mkdir kiff-deployment
cd kiff-deployment
git init

# Backend und Frontend als Submodules hinzufügen
git submodule add https://github.com/YOUR_USERNAME/kiff-ai-backend.git backend
git submodule add https://github.com/YOUR_USERNAME/kiff-ai-frontend.git frontend

# Docker-Compose und Deployment-Konfiguration hinzufügen
# (siehe unten)

# Committen
git add .
git commit -m "Initial deployment setup with backend and frontend submodules
# Als Submodule hinzufügen
git submodule add https://github.com/YOUR_USERNAME/kiff-ai-frontend.git frontend

# Alten Backup-Ordner löschen
Remove-Item -Recurse -Force frontend_backup

# Änderungen committen
git add .gitmodules frontend
git commit -m "Add frontend as git submodule"
```

### 4. Submodule auf anderen Systemen klonen

Wenn du das Projekt auf einem anderen System klonst:

```powershell
# Hauptrepo klonen
git clone <hauptrepo-url>
cd langchain

# Submodules initialisieren und laden
git submodule update --init --recursive
```

### 5. Frontend-Updates im Hauptrepo übernehmen

Wenn du im Frontend-Repo Änderungen machst:

```powershell
# Im frontend-Ordner
cd frontend
git add .
git commit -m "Update features"
git push

# Im Hauptrepo
cd ..
git add frontend
git commit -m "Update frontend submodule"
git push
```

## Alternative: Frontend-Ordner vorerst behalten

Falls du das Submodule-Setup später machen willst:
- Das Frontend funktioniert auch ohne Submodule
- Du kannst vorerst normal im `frontend/` Ordner arbeiten
- Die Git-Historie bleibt erhalten und kann später als Submodule eingebunden werden

## Empfehlung

Für Entwicklung auf einem System: **Vorerst ohne Submodule arbeiten**
- Einfacher, weniger Komplexität
- Frontend läuft bereits

Für Deployment/Team: **Submodule einrichten**
- Saubere Trennung
- Separate Versionierung
- Einfacheres Deployment
