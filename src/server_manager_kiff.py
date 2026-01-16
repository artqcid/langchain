"""
server_manager_kiff.py

Verwaltet Lifecycle von llama.cpp und MCP Servern
- Startet Server mit Health-Checks
- Wechselt Modelle ohne Server-Neuzusammensetzung (falls möglich)
- Stoppt Server sauber
"""

import json
import os
import subprocess
import time
import requests
from pathlib import Path
from typing import Optional, Dict
from src.config.model_registry_kiff import ModelRegistry


class ServerManager:
    """Manages llama.cpp and MCP server lifecycle"""

    def __init__(self, config_path: str = "config/servers_kiff.json"):
        """
        Args:
            config_path: Pfad zur servers_kiff.json
        """
        self.config_path = config_path
        self.config = self._load_config()
        self.model_registry = ModelRegistry()
        self.current_model: Optional[str] = None
        self.llama_process = None
        self.mcp_process = None

    def _load_config(self) -> Dict:
        """Lädt servers_kiff.json"""
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"Config nicht gefunden: {self.config_path}")

        with open(self.config_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def start_all_servers(self, model_name: Optional[str] = None) -> bool:
        """
        Startet llama.cpp und MCP Server

        Args:
            model_name: Modell-Name (Default aus Registry)

        Returns:
            True bei erfolg, False bei Fehler
        """
        if not model_name:
            model_name = self.model_registry.get_default_model()

        # Starte llama.cpp
        if not self.start_llama_server(model_name):
            return False

        # Starte MCP
        if not self.start_mcp_server():
            return False

        self.current_model = model_name
        return True

    def start_llama_server(self, model_name: str) -> bool:
        """
        Startet llama.cpp Server mit spezifischem Modell

        Args:
            model_name: Modell aus Registry

        Returns:
            True bei erfolg
        """
        # Hole Modell-Config
        model_config = self.model_registry.get_model_config(model_name)
        if not model_config:
            print(f"[KIFF] ERROR: Modell nicht gefunden: {model_name}")
            return False

        # Validiere Pfade
        if not self.model_registry.validate_model_paths(model_name):
            print(f"[KIFF] ERROR: Modell-Dateien nicht gefunden für: {model_name}")
            return False

        # Hole Script-Pfad
        launch_script = self.config["llama_server"]["launch_script"]
        if not Path(launch_script).exists():
            print(f"[KIFF] ERROR: Launch-Script nicht gefunden: {launch_script}")
            return False

        # Vorbereite PowerShell Aufruf
        model_path = model_config["model_path"]
        gpu_layers = model_config["gpu_layers"]
        context_size = model_config["context_size"]
        lora_path = model_config.get("lora_path", "")

        print(f"[KIFF] Starte llama.cpp mit Modell: {model_name}")

        try:
            # Rufe PowerShell-Script auf
            ps_cmd = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                launch_script,
                "-model_path",
                model_path,
                "-gpu_layers",
                str(gpu_layers),
                "-context_size",
                str(context_size),
            ]

            if lora_path:
                ps_cmd.extend(["-lora_path", lora_path])

            self.llama_process = subprocess.Popen(
                ps_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0,
            )

            # Health-Check: Warte bis Server antwortet
            if self._health_check_llama():
                print(f"[KIFF] llama.cpp Server läuft auf Port 8080")
                self.current_model = model_name
                return True
            else:
                print(f"[KIFF] ERROR: llama.cpp Server konnte nicht erreicht werden")
                return False

        except Exception as e:
            print(f"[KIFF] ERROR beim Starten von llama.cpp: {e}")
            return False

    def start_mcp_server(self) -> bool:
        """Startet MCP Server"""
        launch_script = self.config["mcp_server"]["launch_script"]
        if not Path(launch_script).exists():
            print(f"[KIFF] WARNING: MCP Launch-Script nicht gefunden: {launch_script}")
            return False

        try:
            ps_cmd = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                launch_script,
            ]

            self.mcp_process = subprocess.Popen(
                ps_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0,
            )

            time.sleep(1)  # Kurze Wartezeit für MCP-Start
            print(f"[KIFF] MCP Server gestartet")
            return True

        except Exception as e:
            print(f"[KIFF] WARNING: Fehler beim Starten von MCP: {e}")
            # MCP ist optional, nicht kritisch
            return True

    def _health_check_llama(self) -> bool:
        """Prüft ob llama.cpp:8080 antwortet"""
        health_url = self.config["llama_server"]["health_check_url"]
        timeout = self.config["llama_server"]["startup_timeout_seconds"]
        retry_delay = self.config["llama_server"]["retry_delay_seconds"]

        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                response = requests.get(health_url, timeout=2)
                if response.status_code == 200:
                    return True
            except requests.exceptions.RequestException:
                pass

            time.sleep(retry_delay)

        return False

    def is_healthy(self) -> bool:
        """Prüft ob llama.cpp Server noch läuft"""
        try:
            health_url = self.config["llama_server"]["health_check_url"]
            response = requests.get(health_url, timeout=2)
            return response.status_code == 200
        except:
            return False

    def switch_model(self, new_model_name: str) -> bool:
        """
        Wechselt zu anderem Modell (stoppt und startet Server neu)

        Args:
            new_model_name: Neues Modell

        Returns:
            True bei erfolg
        """
        if new_model_name == self.current_model:
            print(f"[KIFF] Modell ist bereits aktiv: {new_model_name}")
            return True

        print(f"[KIFF] Wechsele Modell: {self.current_model} → {new_model_name}")

        # Stoppe aktuellen Server
        self.stop_llama_server()

        # Starte mit neuem Modell
        success = self.start_llama_server(new_model_name)
        if success:
            self.current_model = new_model_name
            print(f"[KIFF] Modell erfolgreich gewechselt zu: {new_model_name}")
        else:
            print(f"[KIFF] ERROR: Modell-Wechsel fehlgeschlagen")

        return success

    def stop_all_servers(self) -> None:
        """Stoppt llama.cpp und MCP Server"""
        self.stop_llama_server()
        self.stop_mcp_server()

    def stop_llama_server(self) -> None:
        """Stoppt llama.cpp Server"""
        stop_script = self.config["llama_server"]["stop_script"]
        if not Path(stop_script).exists():
            print(f"[KIFF] WARNING: Stop-Script nicht gefunden: {stop_script}")
            return

        try:
            ps_cmd = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                stop_script,
            ]

            subprocess.run(ps_cmd, timeout=5)
            print(f"[KIFF] llama.cpp Server gestoppt")

        except Exception as e:
            print(f"[KIFF] Fehler beim Stoppen von llama.cpp: {e}")

    def stop_mcp_server(self) -> None:
        """Stoppt MCP Server"""
        stop_script = self.config["mcp_server"]["stop_script"]
        if not Path(stop_script).exists():
            print(f"[KIFF] WARNING: MCP Stop-Script nicht gefunden: {stop_script}")
            return

        try:
            ps_cmd = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                stop_script,
            ]

            subprocess.run(ps_cmd, timeout=5)
            print(f"[KIFF] MCP Server gestoppt")

        except Exception as e:
            print(f"[KIFF] WARNING: Fehler beim Stoppen von MCP: {e}")

    def get_current_model(self) -> Optional[str]:
        """Gibt aktuell aktives Modell zurück"""
        return self.current_model
