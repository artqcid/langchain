"""
mcp_context_loader_kiff.py

Lädt Context-Sets aus web_context_sets.json / web_context_sets.kiff.json
- Lädt verfügbare Context-Tags (@excel, @word, @bpmn etc.)
- Gibt formatierte Kontext-Strings für System-Prompts
"""

import json
import os
from typing import Dict, List, Optional


class MCPContextLoader:
    """Verwaltet MCP Context-Sets"""

    def __init__(
        self,
        default_context_path: str = "C:\\mcp\\web_context_sets.json",
        kiff_context_path: str = "C:\\mcp\\web_context_sets.kiff.json",
    ):
        """
        Args:
            default_context_path: Pfad zu web_context_sets.json
            kiff_context_path: Pfad zu web_context_sets.kiff.json
        """
        self.default_context_path = default_context_path
        self.kiff_context_path = kiff_context_path
        self.contexts = {}
        self._load_contexts()

    def _load_contexts(self) -> None:
        """Lädt Context-Sets aus JSON Dateien"""
        # Lade default contexts
        if os.path.exists(self.default_context_path):
            try:
                with open(self.default_context_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Erwarte Struktur: { "contexts": { "@tag": {...}, ... } }
                    if "contexts" in data:
                        self.contexts.update(data["contexts"])
            except Exception as e:
                print(f"[KIFF] WARNING: Konnte default contexts nicht laden: {e}")

        # Lade kiff contexts (überschreiben default falls gleiche Tags)
        if os.path.exists(self.kiff_context_path):
            try:
                with open(self.kiff_context_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if "contexts" in data:
                        self.contexts.update(data["contexts"])
            except Exception as e:
                print(f"[KIFF] WARNING: Konnte kiff contexts nicht laden: {e}")

    def get_available_tags(self) -> List[str]:
        """Gibt Liste aller verfügbaren Context-Tags zurück"""
        return sorted(list(self.contexts.keys()))

    def get_context(self, tag: str) -> Optional[str]:
        """
        Gibt Kontext für einen Tag zurück

        Args:
            tag: Context-Tag (z.B. "@excel", "@bpmn")

        Returns:
            Context-String oder None
        """
        if tag not in self.contexts:
            return None

        context_data = self.contexts[tag]

        # Wenn es ein String ist, direkter Return
        if isinstance(context_data, str):
            return context_data

        # Wenn es ein Dict ist, versuche "content" zu extrapolieren
        if isinstance(context_data, dict):
            if "content" in context_data:
                return context_data["content"]
            # Oder serialisiere das ganze Dict
            return json.dumps(context_data, ensure_ascii=False)

        return str(context_data)

    def get_contexts_for_tags(self, tags: List[str]) -> str:
        """
        Gibt kombinierte Kontexte für mehrere Tags zurück (für System-Prompt)

        Args:
            tags: Liste von Tags [@excel, @bpmn, ...]

        Returns:
            Formatierter Context-String
        """
        contexts = []
        for tag in tags:
            context = self.get_context(tag)
            if context:
                contexts.append(f"=== {tag} ===\n{context}")

        if not contexts:
            return ""

        return "\n\n".join(contexts)

    def format_system_prompt_with_context(
        self, base_prompt: str, tags: List[str]
    ) -> str:
        """
        Fügt Kontexte in System-Prompt ein

        Args:
            base_prompt: Base System-Prompt
            tags: Context-Tags

        Returns:
            Prompt mit eingefügten Kontexten
        """
        contexts = self.get_contexts_for_tags(tags)

        if contexts:
            return f"{base_prompt}\n\n--- KONTEXTE ---\n{contexts}"
        else:
            return base_prompt
