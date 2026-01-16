"""
word_tools_kiff.py

Word-Datei-Operationen mit python-docx
- Erstellen, Ändern, Lesen von Word-Dokumenten
- Templates
"""

import os
from pathlib import Path
from typing import List, Optional
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


class WordToolKiff:
    """Word-Datei Operationen"""

    def __init__(self, output_dir: str = "./documents/output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_document(
        self, title: str, content: str, filename: Optional[str] = None
    ) -> str:
        """
        Erstellt ein neues Word-Dokument

        Args:
            title: Dokument-Titel
            content: Dokument-Inhalt
            filename: Dateiname (optional)

        Returns:
            Pfad zur erstellten Datei
        """
        doc = Document()

        # Titel
        title_para = doc.add_heading(title, level=1)
        title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Inhalt
        for line in content.split("\n"):
            if line.strip():
                doc.add_paragraph(line)

        # Speichern
        if not filename:
            filename = f"{title.replace(' ', '_')}.docx"

        filepath = self.output_dir / filename
        doc.save(str(filepath))

        return str(filepath)

    def add_to_document(
        self, filepath: str, content: str, heading: Optional[str] = None
    ) -> str:
        """
        Fügt Inhalt zu bestehendem Dokument hinzu

        Args:
            filepath: Pfad zur existierenden Word-Datei
            content: Zu addierender Inhalt
            heading: Optionale Überschrift

        Returns:
            Pfad zur aktualisierten Datei
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"Dokument nicht gefunden: {filepath}")

        doc = Document(filepath)

        if heading:
            doc.add_heading(heading, level=2)

        for line in content.split("\n"):
            if line.strip():
                doc.add_paragraph(line)

        doc.save(filepath)
        return filepath

    def read_document(self, filepath: str) -> str:
        """Liest Inhalt eines Word-Dokuments"""
        if not Path(filepath).exists():
            raise FileNotFoundError(f"Dokument nicht gefunden: {filepath}")

        doc = Document(filepath)
        content = []

        for para in doc.paragraphs:
            if para.text.strip():
                content.append(para.text)

        return "\n".join(content)

    def create_betriebskonzept(
        self,
        event_name: str,
        verantwortliche: str,
        ablauf: str,
        sicherheit: str,
        notfallplan: str,
    ) -> str:
        """
        Erstellt ein Betriebskonzept-Dokument

        Args:
            event_name: Name des Events
            verantwortliche: Verantwortliche Personen
            ablauf: Ablauf-Beschreibung
            sicherheit: Sicherheitsvorkehrungen
            notfallplan: Notfallplan

        Returns:
            Pfad zur erstellten Datei
        """
        doc = Document()

        # Titel
        title = doc.add_heading(f"Betriebskonzept: {event_name}", level=1)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Verantwortliche
        doc.add_heading("Verantwortliche", level=2)
        doc.add_paragraph(verantwortliche)

        # Ablauf
        doc.add_heading("Ablauf", level=2)
        doc.add_paragraph(ablauf)

        # Sicherheit
        doc.add_heading("Sicherheitsvorkehrungen", level=2)
        doc.add_paragraph(sicherheit)

        # Notfallplan
        doc.add_heading("Notfallplan", level=2)
        doc.add_paragraph(notfallplan)

        # Speichern
        filename = f"Betriebskonzept_{event_name.replace(' ', '_')}.docx"
        filepath = self.output_dir / filename
        doc.save(str(filepath))

        return str(filepath)
