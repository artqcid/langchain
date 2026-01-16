"""
profile_agent_kiff.py

Multi-Profil LangChain Agent mit Tools
- default, kiff, coding Profile
- Automatische Tool-Integration
- MCP-Context-Anreicherung
"""

import json
import os
from typing import Dict, List, Optional, Any
from langchain_core.tools import tool
from langchain_core.language_models.base import BaseLanguageModel
from src.llm.mcp_context_loader_kiff import MCPContextLoader
from src.tools.word_tools_kiff import WordToolKiff
from src.tools.excel_tools_kiff import ExcelToolKiff
from src.tools.search_tools_kiff import SearchToolKiff


class ProfileAgentKiff:
    """Multi-Profil Agent mit LangChain"""

    def __init__(
        self,
        llm: BaseLanguageModel,
        profiles_config_path: str = "config/profiles_kiff.json",
    ):
        """
        Args:
            llm: LangChain LLM Instanz
            profiles_config_path: Pfad zu profiles_kiff.json
        """
        self.llm = llm
        self.profiles_config_path = profiles_config_path
        self.profiles = self._load_profiles()
        self.current_profile = "default"
        self.context_loader = MCPContextLoader()
        self.agents = {}
        self._initialize_tools()
        self._initialize_agents()

    def _load_profiles(self) -> Dict:
        """Lädt Profile aus profiles_kiff.json"""
        if not os.path.exists(self.profiles_config_path):
            raise FileNotFoundError(f"Profile-Config nicht gefunden: {self.profiles_config_path}")

        with open(self.profiles_config_path, "r", encoding="utf-8") as f:
            return json.load(f).get("profiles", {})

    def _initialize_tools(self) -> None:
        """Initialisiert verfügbare Tools"""
        self.word_tool = WordToolKiff()
        self.excel_tool = ExcelToolKiff()
        self.search_tool = SearchToolKiff()

    def _initialize_agents(self) -> None:
        """Initialisiert Agenten für jedes Profil"""
        for profile_name in self.profiles.keys():
            self.agents[profile_name] = self._create_agent_for_profile(profile_name)

    def _create_agent_for_profile(self, profile_name: str):
        """Erstellt Agent für spezifisches Profil"""
        profile = self.profiles[profile_name]
        system_prompt = profile["system_prompt"]
        context_tags = profile.get("context_tags", [])

        # Anreiche Prompt mit Context
        enriched_prompt = self.context_loader.format_system_prompt_with_context(
            system_prompt, context_tags
        )

        # Einfache Agent-Struktur: System Prompt + LLM
        # Diese wird erweitert mit Tool-Integration später
        return {
            "llm": self.llm,
            "system_prompt": enriched_prompt,
            "profile_name": profile_name,
        }

    def _get_tools_for_profile(self, profile_name: str) -> List[Any]:
        """Gibt Tools für spezifisches Profil zurück"""
        tools = []

        # Base Tools für alle Profile
        @tool
        def document_search(query: str) -> str:
            """Sucht Dokumente (Word, Excel) im Verzeichnis"""
            docs = self.search_tool.list_documents()
            return f"Gefundene Dokumente: {json.dumps(docs)}"

        tools.append(document_search)

        # Profil-spezifische Tools
        if profile_name in ["kiff", "default"]:
            @tool
            def create_document(title: str, content: str) -> str:
                """Erstellt ein Word-Dokument"""
                doc = self.word_tool.create_document(title, content)
                return f"Dokument erstellt: {doc}"

            @tool
            def create_spreadsheet(title: str) -> str:
                """Erstellt ein Excel-Spreadsheet"""
                excel = self.excel_tool.create_spreadsheet(title)
                return f"Spreadsheet erstellt: {excel}"

            tools.append(create_document)
            tools.append(create_spreadsheet)

        if profile_name == "kiff":
            @tool
            def create_betriebskonzept(event_name: str) -> str:
                """Erstellt ein Betriebskonzept-Dokument für Events"""
                doc = self.word_tool.create_document(f"Betriebskonzept {event_name}", "")
                return f"Betriebskonzept erstellt: {doc}"

            tools.append(create_betriebskonzept)

        return tools

    def set_profile(self, profile_name: str) -> bool:
        """
        Wechselt zu anderem Profil

        Args:
            profile_name: Profil-Name

        Returns:
            True bei erfolg
        """
        if profile_name not in self.profiles:
            print(f"[KIFF] Profil nicht gefunden: {profile_name}")
            return False

        self.current_profile = profile_name
        print(f"[KIFF] Profil gewechselt zu: {profile_name}")
        return True

    def get_available_profiles(self) -> List[str]:
        """Gibt verfügbare Profile zurück"""
        return list(self.profiles.keys())

    def get_profile_description(self, profile_name: str) -> str:
        """Gibt Beschreibung eines Profils zurück"""
        profile = self.profiles.get(profile_name, {})
        return profile.get("description", profile_name)

    def run(self, query: str, profile_name: Optional[str] = None) -> str:
        """
        Führt Query mit Agent aus

        Args:
            query: Nutzer-Input
            profile_name: Profil (optional, sonst current)

        Returns:
            Agent-Output
        """
        if profile_name:
            self.set_profile(profile_name)

        agent_config = self.agents.get(self.current_profile)
        if not agent_config:
            return f"Profil nicht verfügbar: {self.current_profile}"

        try:
            # Einfache LLM-Ausführung mit System-Prompt
            llm = agent_config["llm"]
            system_prompt = agent_config["system_prompt"]
            
            from langchain_core.messages import SystemMessage, HumanMessage
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=query),
            ]
            
            result = llm.invoke(messages)
            return result.content if hasattr(result, 'content') else str(result)
        except Exception as e:
            return f"Fehler bei Agent-Ausführung: {e}"
