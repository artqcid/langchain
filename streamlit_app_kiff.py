"""
streamlit_app_kiff.py

Streamlit Web-UI für KIFF LangChain Agent
- Server-Lifecycle-Management (llama.cpp + MCP)
- Multi-Profil Chat-Interface
- Modell-Selector
- File-Upload & Download
"""

import streamlit as st
import os
import sys
import warnings
import json
from pathlib import Path

# Suppress Pydantic V1 compatibility warning with Python 3.14+
warnings.filterwarnings('ignore', message='Core Pydantic V1 functionality')

# Füge src zu Python Path hinzu
sys.path.insert(0, str(Path(__file__).parent))

from src.server_manager_kiff import ServerManager
from src.config.model_registry_kiff import ModelRegistry
from src.llm.llama_client_kiff import LlamaClientKiff
from src.agents.profile_agent_kiff import ProfileAgentKiff


# ============================================================================
# CHAT PERSISTENCE
# ============================================================================

CHAT_HISTORY_FILE = Path("./documents/chat_history.json")

def load_chat_history():
    """Lädt Chat-Verlauf aus JSON-Datei"""
    if CHAT_HISTORY_FILE.exists():
        try:
            with open(CHAT_HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_chat_history(chat_history):
    """Speichert Chat-Verlauf in JSON-Datei"""
    try:
        CHAT_HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CHAT_HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(chat_history, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Fehler beim Speichern des Chats: {e}")


# ============================================================================
# PAGE CONFIG
# ============================================================================

st.set_page_config(
    page_title="KIFF LangChain Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

@st.cache_resource
def init_server_manager():
    """Initialisiert Server Manager (nur einmal pro Session)"""
    return ServerManager()


@st.cache_resource
def init_model_registry():
    """Initialisiert Model Registry (nur einmal pro Session)"""
    return ModelRegistry()


@st.cache_resource
def init_llm_client():
    """Initialisiert LLM Client (nur einmal pro Session)"""
    return LlamaClientKiff()


@st.cache_resource
def init_agent(llm_client):
    """Initialisiert Agent (nur einmal pro Session)"""
    try:
        return ProfileAgentKiff(llm=llm_client)
    except Exception as e:
        st.error(f"❌ Fehler beim Initialisieren des Agenten: {e}")
        return None


# Initialisiere Session State
if "server_manager" not in st.session_state:
    st.session_state.server_manager = init_server_manager()

if "model_registry" not in st.session_state:
    st.session_state.model_registry = init_model_registry()

if "llm_client" not in st.session_state:
    st.session_state.llm_client = init_llm_client()

if "agent" not in st.session_state:
    st.session_state.agent = init_agent(st.session_state.llm_client)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = load_chat_history()

if "servers_running" not in st.session_state:
    st.session_state.servers_running = False

if "current_model" not in st.session_state:
    st.session_state.current_model = st.session_state.model_registry.get_default_model()

if "current_profile" not in st.session_state:
    st.session_state.current_profile = "default"

if "agent_status" not in st.session_state:
    st.session_state.agent_status = ""


# ============================================================================
# SIDEBAR - SERVER CONTROL & CONFIGURATION
# ============================================================================

with st.sidebar:
    # === Titel oben in Sidebar ===
    st.markdown('<p style="font-size:28px; font-weight:600; margin-top:-60px; margin-bottom:-5px;">🤖 KIFF AI Agent 1.0</p>', unsafe_allow_html=True)

    st.header("⚙️ Konfiguration")
    
    # === Chat löschen Button ===
    if st.button("🗑️ Chat löschen", use_container_width=True):
        st.session_state.chat_history = []
        save_chat_history([])
        st.success("Chat gelöscht!")

    # === Server Status ===
    with st.expander("🖥️ Server Status", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🟢 Starten", use_container_width=True, key="btn_start"):
                with st.spinner("Starte Server..."):
                    success = st.session_state.server_manager.start_all_servers(
                        model_name=st.session_state.current_model
                    )
                    if success:
                        st.session_state.servers_running = True
                        st.success("✅ Server gestartet!")
                    else:
                        st.error("❌ Fehler beim Starten der Server!")

        with col2:
            if st.button("🛑 Stoppen", use_container_width=True, key="btn_stop"):
                with st.spinner("Stoppe Server..."):
                    st.session_state.server_manager.stop_all_servers()
                    st.session_state.servers_running = False
                    st.success("✅ Server gestoppt!")

        # Status Anzeige
        if st.session_state.servers_running or st.session_state.server_manager.is_healthy():
            st.success("🟢 Server läuft")
            st.session_state.servers_running = True
        else:
            st.warning("🔴 Server nicht aktiv")
            st.session_state.servers_running = False

    # === Modell-Selector ===
    with st.expander("🤖 Modell-Auswahl", expanded=False):
        available_models = st.session_state.model_registry.get_available_models()

        new_model = st.selectbox(
            "Wechsle Modell:",
            options=available_models,
            index=available_models.index(st.session_state.current_model)
            if st.session_state.current_model in available_models
            else 0,
            format_func=lambda x: st.session_state.model_registry.get_model_details(x),
        )

        if new_model != st.session_state.current_model:
            st.session_state.current_model = new_model
            if st.session_state.servers_running:
                with st.spinner(f"Wechsle zu {new_model}..."):
                    success = st.session_state.server_manager.switch_model(new_model)
                    if success:
                        st.success(f"✅ Modell gewechselt zu {new_model}")
                    else:
                        st.error(f"❌ Fehler beim Modell-Wechsel!")
            else:
                st.info(f"Modell wird beim nächsten Server-Start geladen: {new_model}")

    # === Profil-Selector ===
    with st.expander("👤 Agent-Profil", expanded=False):
        if st.session_state.agent:
            profiles = st.session_state.agent.get_available_profiles()
            new_profile = st.selectbox(
                "Wähle Profil:",
                options=profiles,
                index=profiles.index(st.session_state.current_profile)
                if st.session_state.current_profile in profiles
                else 0,
                format_func=lambda x: f"{x} - {st.session_state.agent.get_profile_description(x)}",
            )

            if new_profile != st.session_state.current_profile:
                st.session_state.current_profile = new_profile
                st.session_state.agent.set_profile(new_profile)
                st.success(f"✅ Profil gewechselt zu {new_profile}")
                st.session_state.chat_history = []  # Optional: Chat leeren bei Profil-Wechsel
                st.rerun()

    # === Dokumente Abschnitt ===
    with st.expander("📄 Dokumente", expanded=False):
        st.write("**Output:** `./documents/output/`")
        if Path("./documents/output").exists():
            files = list(Path("./documents/output").glob("*"))
            if files:
                st.write(f"{len(files)} Dateien")
                for file in files[:3]:
                    st.write(f"- {file.name}")
            else:
                st.write("Keine Dateien")
        
        st.write("**Input:** `./documents/input/`")
        if Path("./documents/input").exists():
            files = list(Path("./documents/input").glob("*"))
            if files:
                st.write(f"{len(files)} Dateien")
                for file in files[:3]:
                    st.write(f"- {file.name}")
            else:
                st.write("Keine Dateien")


# ============================================================================
# MAIN AREA - CHAT INTERFACE
# ============================================================================

# CSS für fixierten Header und Chat-Container
st.markdown("""
    <style>
    /* Normale Padding-Einstellungen */
    .main .block-container {
        padding-top: 1rem !important;
        max-width: 100%;
    }
    /* Sticky Chat-Header - bleibt beim Scrollen oben */
    .chat-header-sticky {
        position: sticky;
        top: 0;
        background-color: #0e1117;
        z-index: 999;
        padding: 10px 0 8px 0;
        margin: -1rem 0 10px 0;
        border-bottom: 1px solid #333;
    }
    .chat-container {
        height: 500px;
        overflow-y: auto;
        padding: 20px;
        border: 1px solid #000;
        border-radius: 5px;
        margin-bottom: 20px;
        background-color: #000000;
    }
    .spinner {
        display: inline-block;
        width: 16px;
        height: 16px;
        border: 3px solid rgba(255, 165, 0, 0.3);
        border-top-color: #ffa500;
        border-radius: 50%;
        animation: spin 0.8s linear infinite;
    }
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    </style>
""", unsafe_allow_html=True)

# Sticky Chat-Titel Container
st.markdown('<div class="chat-header-sticky"><div style="font-size:24px; font-weight:600;">💬 Chat mit Agent</div></div>', unsafe_allow_html=True)

# Status und Cancel Button
status_display = f'<span class="spinner"></span> {st.session_state.agent_status}' if st.session_state.agent_status else ""
if st.session_state.agent_status:
    col_status, col_cancel = st.columns([0.9, 0.1])
    with col_status:
        st.markdown(f'<div style="font-size:14px; color:#ffa500; margin:0 0 5px 0; display:flex; align-items:center; gap:8px;">{status_display}</div>', unsafe_allow_html=True)
    with col_cancel:
        if st.button("❌", key="cancel_request", help="Anfrage abbrechen"):
            if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "user":
                st.session_state.chat_history[-1]["cancelled"] = True
                save_chat_history(st.session_state.chat_history)
            st.session_state.agent_status = ""
            st.rerun()

# Chat History in scrollbarem Container
chat_container = st.container(height=500, border=True)
with chat_container:
    if st.session_state.chat_history:
        for i, msg in enumerate(st.session_state.chat_history):
            if msg["role"] == "user":
                # Prüfe ob abgebrochen
                if msg.get("cancelled", False):
                    # Rotes Feld für abgebrochene Anfrage
                    st.markdown('<div style="padding:10px; margin:10px 0; border-radius:5px; background-color:#8b0000; color:#ffffff;">❌ <b>Anfrage abgebrochen</b></div>', unsafe_allow_html=True)
                else:
                    # Blaues Feld mit Text und Button zusammen
                    user_container = st.container()
                    with user_container:
                        col1, col2 = st.columns([0.9, 0.1])
                        with col1:
                            st.markdown(f'<div style="padding:10px; margin:10px 0 10px 0; border-radius:5px; background-color:#0a2a52; color:#ffffff; min-height:50px; display:flex; align-items:center;">👤 <b>Du:</b> {msg["content"]}</div>', unsafe_allow_html=True)
                        with col2:
                            st.markdown('<div style="margin-top:10px;"></div>', unsafe_allow_html=True)
                            if st.button("🔄", key=f"repeat_{i}", help="Frage wiederholen"):
                                if st.session_state.servers_running and st.session_state.agent:
                                    st.session_state.agent_status = "🤖 Agent denkt nach..."
                                    st.rerun()
                                    try:
                                        response = st.session_state.agent.run(
                                            query=msg["content"],
                                            profile_name=st.session_state.current_profile,
                                        )
                                        st.session_state.chat_history.append({"role": "user", "content": msg["content"]})
                                        st.session_state.chat_history.append({"role": "assistant", "content": response})
                                        save_chat_history(st.session_state.chat_history)
                                        st.session_state.agent_status = ""
                                        st.rerun()
                                    except Exception as e:
                                        st.session_state.agent_status = ""
                                        st.error(f"❌ Fehler: {e}")
            else:
                st.markdown(f'<div style="padding:10px; margin:10px 0; border-radius:5px; background-color:#151515; color:#ffffff;">🤖 <b>Agent:</b> {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.info("Noch keine Nachrichten. Stelle eine Frage!")

# Auto-Scroll zum Ende des Containers
st.markdown("""
<script>
    setTimeout(function() {
        var containers = window.parent.document.querySelectorAll('[data-testid="stVerticalBlock"]');
        containers.forEach(function(container) {
            if (container.style.height === '500px') {
                container.scrollTop = container.scrollHeight;
            }
        });
    }, 100);
</script>
""", unsafe_allow_html=True)

# Chat Input - fixiert unten
if not st.session_state.servers_running:
    st.warning("⚠️ Server nicht aktiv. Bitte starten zum Chatten!")
else:
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([0.85, 0.15])
        with col1:
            user_input = st.text_input(
                "Deine Frage:",
                placeholder="z.B. 'Erstelle ein Betriebskonzept für unser Event...'",
                key="chat_input_field"
            )
        with col2:
            st.markdown('<div style="margin-top:26px;"></div>', unsafe_allow_html=True)
            send_button = st.form_submit_button("Senden ➤")

    if send_button and user_input:
        # Füge User-Message zu History hinzu
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        save_chat_history(st.session_state.chat_history)

        # Führe Agent aus
        if st.session_state.agent:
            st.session_state.agent_status = f"🤖 Agent denkt nach mit Profil '{st.session_state.current_profile}'..."
            st.rerun()
            try:
                response = st.session_state.agent.run(
                    query=user_input,
                    profile_name=st.session_state.current_profile,
                )
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": response}
                )
                save_chat_history(st.session_state.chat_history)
                st.session_state.agent_status = ""
                st.success("✅ Antwort erhalten!")
                st.rerun()
            except Exception as e:
                st.session_state.agent_status = ""
                st.error(f"❌ Fehler: {e}")
        else:
            st.error("❌ Agent nicht initialisiert!")
        
        st.rerun()  # Reload um Input-Feld zu leeren


# ============================================================================
# CLEANUP ON EXIT
# ============================================================================

def cleanup():
    """Wird aufgerufen wenn Session endet"""
    if st.session_state.servers_running:
        st.session_state.server_manager.stop_all_servers()


st.cache_data.clear()
atexit_handler = cleanup
