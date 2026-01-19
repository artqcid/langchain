# Vue Frontend Setup Guide

## Übersicht

Dieses Dokument beschreibt, wie das Vue.js Frontend als Git-Submodul in das KIFF-Projekt integriert wird.

## Voraussetzungen

- Node.js >= 18
- Git
- Backend-API läuft auf `http://localhost:8000`

## Neues Vue-Projekt erstellen

```bash
# Vue-Projekt mit Vite erstellen
npm create vue@latest kiff-frontend

# Optionen wählen:
# ✔ TypeScript? Yes
# ✔ JSX Support? No
# ✔ Vue Router? Yes
# ✔ Pinia? Yes
# ✔ Vitest? Yes
# ✔ ESLint? Yes
# ✔ Prettier? Yes

cd kiff-frontend
npm install
```

## Als Git-Submodul einrichten

```powershell
# Im Hauptrepo (langchain/)
git submodule add https://github.com/<user>/kiff-frontend.git frontend

# Submodule initialisieren
git submodule init
git submodule update --recursive
```

## Vite-Konfiguration

`frontend/vite.config.ts`:

```typescript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        secure: false
      }
    }
  }
})
```

## API-Client generieren

### OpenAPI TypeScript Client

```bash
cd frontend

# Generator installieren
npm install --save-dev @openapitools/openapi-generator-cli

# Client generieren
npx openapi-generator-cli generate \
  -i http://localhost:8000/api/v1/openapi.json \
  -g typescript-fetch \
  -o src/api/generated

# Oder mit Package-Script:
npm run generate-api
```

`package.json` erweitern:

```json
{
  "scripts": {
    "generate-api": "openapi-generator-cli generate -i http://localhost:8000/api/v1/openapi.json -g typescript-fetch -o src/api/generated"
  }
}
```

## Projektstruktur

```
frontend/
├── src/
│   ├── api/
│   │   ├── generated/      # Generierter API-Client
│   │   └── client.ts       # API-Client-Wrapper
│   ├── components/
│   │   ├── Chat/
│   │   │   ├── ChatWindow.vue
│   │   │   ├── MessageList.vue
│   │   │   └── MessageInput.vue
│   │   ├── Documents/
│   │   │   ├── DocumentList.vue
│   │   │   └── DocumentUpload.vue
│   │   ├── Config/
│   │   │   ├── ModelSelector.vue
│   │   │   └── ProfileSelector.vue
│   │   └── Common/
│   │       ├── Header.vue
│   │       └── Sidebar.vue
│   ├── views/
│   │   ├── ChatView.vue
│   │   ├── DocumentsView.vue
│   │   ├── RAGView.vue
│   │   └── SettingsView.vue
│   ├── stores/
│   │   ├── chat.ts
│   │   ├── config.ts
│   │   └── documents.ts
│   ├── router/
│   │   └── index.ts
│   ├── App.vue
│   └── main.ts
├── public/
├── package.json
├── vite.config.ts
└── tsconfig.json
```

## API-Client-Wrapper

`src/api/client.ts`:

```typescript
import { Configuration, DefaultApi } from './generated'

const config = new Configuration({
  basePath: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json'
  }
})

export const apiClient = new DefaultApi(config)

// Helper functions
export async function sendChatMessage(message: string, sessionId?: string) {
  return await apiClient.sendMessageApiV1ChatMessagesPost({
    chatRequest: {
      message,
      session_id: sessionId,
      profile: 'default'
    }
  })
}

export async function getChatSessions() {
  return await apiClient.getSessionsApiV1ChatSessionsGet()
}

export async function getModels() {
  return await apiClient.getModelsApiV1ConfigModelsGet()
}

export async function getProfiles() {
  return await apiClient.getProfilesApiV1ConfigProfilesGet()
}

export async function uploadDocument(file: File) {
  return await apiClient.uploadDocumentApiV1DocumentsPost({
    file
  })
}

export async function getDocuments() {
  return await apiClient.listDocumentsApiV1DocumentsGet()
}
```

## Pinia Stores

`src/stores/chat.ts`:

```typescript
import { defineStore } from 'pinia'
import { ref } from 'vue'
import { sendChatMessage, getChatSessions } from '@/api/client'
import type { ChatMessage } from '@/api/generated'

export const useChatStore = defineStore('chat', () => {
  const messages = ref<ChatMessage[]>([])
  const sessionId = ref<string>('')
  const isLoading = ref(false)

  async function sendMessage(content: string) {
    isLoading.value = true
    try {
      const response = await sendChatMessage(content, sessionId.value)
      
      // Add user message
      messages.value.push({
        role: 'user',
        content,
        timestamp: new Date().toISOString()
      })
      
      // Add assistant message
      messages.value.push({
        role: 'assistant',
        content: response.message,
        timestamp: response.timestamp
      })
      
      sessionId.value = response.session_id
    } catch (error) {
      console.error('Failed to send message:', error)
      throw error
    } finally {
      isLoading.value = false
    }
  }

  async function loadSessions() {
    try {
      const response = await getChatSessions()
      if (response.sessions.length > 0) {
        messages.value = response.sessions[0].messages
        sessionId.value = response.sessions[0].session_id
      }
    } catch (error) {
      console.error('Failed to load sessions:', error)
    }
  }

  function clearChat() {
    messages.value = []
    sessionId.value = ''
  }

  return {
    messages,
    sessionId,
    isLoading,
    sendMessage,
    loadSessions,
    clearChat
  }
})
```

## Router-Konfiguration

`src/router/index.ts`:

```typescript
import { createRouter, createWebHistory } from 'vue-router'
import ChatView from '@/views/ChatView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/chat'
    },
    {
      path: '/chat',
      name: 'chat',
      component: ChatView
    },
    {
      path: '/documents',
      name: 'documents',
      component: () => import('@/views/DocumentsView.vue')
    },
    {
      path: '/rag',
      name: 'rag',
      component: () => import('@/views/RAGView.vue')
    },
    {
      path: '/settings',
      name: 'settings',
      component: () => import('@/views/SettingsView.vue')
    }
  ]
})

export default router
```

## Development Workflow

### Lokale Entwicklung

```bash
# Terminal 1: Backend API
cd langchain/backend/api
python main.py

# Terminal 2: Vue Frontend
cd langchain/frontend
npm run dev
```

Frontend: http://localhost:5173
Backend API: http://localhost:8000
Swagger Docs: http://localhost:8000/docs

### Submodule Updates

```bash
# Im Frontend-Repo entwickeln
cd frontend
git checkout -b feature/new-chat-ui
# ... changes ...
git commit -m "Add new chat UI"
git push origin feature/new-chat-ui

# Im Hauptrepo Submodule-Commit aktualisieren
cd ..
git add frontend
git commit -m "Update frontend submodule"
git push
```

## Styling

Empfohlene UI-Libraries:
- **Vuetify** - Material Design Components
- **PrimeVue** - Enterprise UI Components
- **Element Plus** - Desktop-focused Components
- **Headless UI** - Unstyled Components (mit Tailwind CSS)

## Testing

```bash
# Unit Tests
npm run test:unit

# E2E Tests (optional)
npm run test:e2e
```

## Build für Produktion

```bash
cd frontend
npm run build

# Output in: frontend/dist/
```

Integration mit Backend:
```python
# In FastAPI main.py
from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="../frontend/dist", html=True), name="static")
```

## Nächste Schritte

1. ✅ Projektstruktur definiert
2. 🔄 Vue-Projekt erstellen und als Submodul einbinden
3. ⏳ Chat-UI implementieren
4. ⏳ Dokument-Verwaltung UI
5. ⏳ RAG-Setup UI
6. ⏳ Settings/Config UI

## Troubleshooting

### API-Client-Generierung schlägt fehl
- Backend läuft? `curl http://localhost:8000/api/v1/openapi.json`
- Generator installiert? `npm install --save-dev @openapitools/openapi-generator-cli`

### Proxy funktioniert nicht
- Vite-Config korrekt? Port 8000 richtig?
- Backend CORS erlaubt localhost:5173?

### Submodule-Updates schlagen fehl
- `git submodule update --remote --merge`
- Bei Konflikten: ins Submodule wechseln und manuell mergen
