"""
excel_tools_kiff.py

Excel-Datei-Operationen mit openpyxl
- Erstellen, Ändern, Lesen von Excel-Dateien
- Formeln, Formatierung
"""

import os
from pathlib import Path
from typing import List, Optional, Dict, Any
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


class ExcelToolKiff:
    """Excel-Datei Operationen"""

    def __init__(self, output_dir: str = "./documents/output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_workbook(self, filename: str = "workbook.xlsx") -> str:
        """
        Erstellt ein neues Excel-Workbook

        Args:
            filename: Dateiname

        Returns:
            Pfad zur erstellten Datei
        """
        wb = Workbook()
        filepath = self.output_dir / filename
        wb.save(str(filepath))
        return str(filepath)

    def add_sheet_with_data(
        self,
        filepath: str,
        sheet_name: str,
        headers: List[str],
        data: List[List[Any]],
    ) -> str:
        """
        Fügt ein Worksheet mit Daten hinzu

        Args:
            filepath: Pfad zur Excel-Datei
            sheet_name: Name des neuen Worksheets
            headers: Spalten-Überschriften
            data: Zeilen-Daten

        Returns:
            Aktualisierter Datei-Pfad
        """
        if Path(filepath).exists():
            wb = load_workbook(filepath)
        else:
            wb = Workbook()
            filepath = self.output_dir / Path(filepath).name

        ws = wb.create_sheet(sheet_name)

        # Header schreiben
        for col_idx, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.value = header
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")

        # Daten schreiben
        for row_idx, row_data in enumerate(data, 2):
            for col_idx, value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                cell.value = value
                cell.alignment = Alignment(horizontal="left", vertical="center")

        wb.save(str(filepath))
        return str(filepath)

    def add_formula(
        self, filepath: str, sheet_name: str, cell: str, formula: str
    ) -> str:
        """
        Fügt eine Formel in eine Zelle ein

        Args:
            filepath: Pfad zur Excel-Datei
            sheet_name: Name des Worksheets
            cell: Zell-Referenz (z.B. "C2")
            formula: Excel-Formel (z.B. "=SUM(A2:A10)")

        Returns:
            Aktualisierter Datei-Pfad
        """
        wb = load_workbook(filepath)
        ws = wb[sheet_name]
        ws[cell] = formula
        wb.save(str(filepath))
        return str(filepath)

    def read_sheet(self, filepath: str, sheet_name: str) -> Dict[str, List]:
        """
        Liest Daten aus einem Worksheet

        Args:
            filepath: Pfad zur Excel-Datei
            sheet_name: Name des Worksheets

        Returns:
            Dict mit "headers" und "data"
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"Datei nicht gefunden: {filepath}")

        wb = load_workbook(filepath)
        ws = wb[sheet_name]

        data = []
        for row in ws.iter_rows(min_row=2, values_only=True):
            if any(cell is not None for cell in row):
                data.append(row)

        headers = []
        for cell in ws[1]:
            headers.append(cell.value)

        return {"headers": headers, "data": data}

    def create_event_budget(
        self,
        event_name: str,
        cost_categories: Dict[str, List[tuple]],
        filename: Optional[str] = None,
    ) -> str:
        """
        Erstellt ein Budget-Spreadsheet für Events

        Args:
            event_name: Name des Events
            cost_categories: Dict mit Kategorien und [(beschreibung, betrag), ...]
            filename: Dateiname

        Returns:
            Pfad zur erstellten Datei
        """
        if not filename:
            filename = f"Budget_{event_name.replace(' ', '_')}.xlsx"

        filepath = self.output_dir / filename
        wb = Workbook()
        ws = wb.active
        ws.title = "Budget"

        # Header
        ws["A1"] = "Event Budget"
        ws["A1"].font = Font(bold=True, size=14)
        ws["A2"] = event_name
        ws["A2"].font = Font(italic=True)

        # Spalten-Header
        row = 4
        ws[f"A{row}"] = "Kategorie"
        ws[f"B{row}"] = "Beschreibung"
        ws[f"C{row}"] = "Betrag (CHF)"
        for cell in [ws[f"A{row}"], ws[f"B{row}"], ws[f"C{row}"]]:
            cell.font = Font(bold=True)

        # Daten
        row = 5
        total_row = None
        for category, items in cost_categories.items():
            for desc, amount in items:
                ws[f"A{row}"] = category
                ws[f"B{row}"] = desc
                ws[f"C{row}"] = amount
                row += 1

        # Total
        total_row = row + 1
        ws[f"A{total_row}"] = "TOTAL"
        ws[f"A{total_row}"].font = Font(bold=True)
        ws[f"C{total_row}"] = f"=SUM(C5:C{row-1})"
        ws[f"C{total_row}"].font = Font(bold=True)

        wb.save(str(filepath))
        return str(filepath)
