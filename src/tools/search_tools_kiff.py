"""
search_tools_kiff.py

Lokale Such-Funktionen
- Dateisuche
- Text-Suche in Dokumenten
"""

import os
from pathlib import Path
from typing import List, Optional


class SearchToolKiff:
    """Lokale Such-Funktionen"""

    def __init__(self, search_root: str = "./"):
        self.search_root = Path(search_root)

    def search_files(
        self, pattern: str, file_types: Optional[List[str]] = None, max_results: int = 20
    ) -> List[str]:
        """
        Sucht Dateien nach Muster

        Args:
            pattern: Dateiname-Muster (z.B. "*.docx", "*budget*")
            file_types: Liste von Dateitypen (z.B. [".docx", ".xlsx"])
            max_results: Maximale Anzahl Ergebnisse

        Returns:
            Liste von Datei-Pfaden
        """
        results = []

        for file_path in self.search_root.rglob(pattern):
            if file_path.is_file():
                if file_types is None or any(file_path.suffix == ft for ft in file_types):
                    results.append(str(file_path))
                    if len(results) >= max_results:
                        break

        return results

    def search_in_directory(
        self, directory: str, pattern: str, max_results: int = 20
    ) -> List[str]:
        """
        Sucht Dateien in spezifischem Verzeichnis

        Args:
            directory: Zielverzeichnis
            pattern: Dateiname-Muster
            max_results: Maximale Anzahl Ergebnisse

        Returns:
            Liste von Datei-Pfaden
        """
        dir_path = Path(directory)
        if not dir_path.exists():
            return []

        results = []
        for file_path in dir_path.rglob(pattern):
            if file_path.is_file():
                results.append(str(file_path))
                if len(results) >= max_results:
                    break

        return results

    def list_documents(
        self, directory: str = "./documents"
    ) -> dict:
        """
        Listet alle Dokumente in einem Verzeichnis auf

        Args:
            directory: Zielverzeichnis

        Returns:
            Dict mit "word" und "excel" Dateien
        """
        dir_path = Path(directory)
        if not dir_path.exists():
            return {"word": [], "excel": []}

        word_files = list(dir_path.rglob("*.docx"))
        excel_files = list(dir_path.rglob("*.xlsx"))

        return {
            "word": [str(f) for f in word_files],
            "excel": [str(f) for f in excel_files],
        }
