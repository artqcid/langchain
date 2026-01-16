"""
auto_updater.py

Auto-Updater für KIFF LangChain Deployments
- Überprüft auf neue Versionen
- Lädt Updates herunter
- Führt Update durch
"""

import os
import sys
import json
import requests
import subprocess
import shutil
import webbrowser
from pathlib import Path
from urllib.request import urlretrieve
from packaging import version

# ============================================================================
# KONFIGURATION
# ============================================================================

GITHUB_REPO = "artqcid/ai-projects"
GITHUB_API = f"https://api.github.com/repos/{GITHUB_REPO}"
CURRENT_VERSION_FILE = "version.json"
UPDATE_DIR = Path("updates")
BACKUP_DIR = Path("backups")

# ============================================================================
# FUNKTIONEN
# ============================================================================

def get_current_version():
    """Hole aktuelle Version"""
    if Path(CURRENT_VERSION_FILE).exists():
        with open(CURRENT_VERSION_FILE, "r") as f:
            data = json.load(f)
            return data.get("version", "1.0.0")
    return "1.0.0"

def check_for_updates():
    """Überprüfe auf neue Versionen"""
    try:
        response = requests.get(f"{GITHUB_API}/releases/latest", timeout=5)
        response.raise_for_status()
        
        latest = response.json()
        latest_version = latest["tag_name"].lstrip("v")
        current_version = get_current_version()
        
        print(f"\n{'='*60}")
        print(f"  UPDATE CHECK")
        print(f"{'='*60}\n")
        print(f"  Aktuelle Version: {current_version}")
        print(f"  Verfügbar:       {latest_version}")
        
        if version.parse(latest_version) > version.parse(current_version):
            print(f"\n  ✓ Update verfügbar: {latest_version}")
            return latest
        else:
            print(f"\n  ✓ Sie verwenden bereits die neueste Version")
            return None
            
    except Exception as e:
        print(f"\n  ✗ Fehler beim Überprüfen von Updates: {e}")
        return None

def download_update(release):
    """Lade Update herunter"""
    print(f"\n{'='*60}")
    print(f"  DOWNLOAD")
    print(f"{'='*60}\n")
    
    UPDATE_DIR.mkdir(exist_ok=True)
    
    # Finde Setup.exe Asset
    setup_asset = None
    for asset in release["assets"]:
        if "Setup.exe" in asset["name"]:
            setup_asset = asset
            break
    
    if not setup_asset:
        print("  ✗ Setup.exe nicht gefunden in Release")
        return None
    
    url = setup_asset["browser_download_url"]
    filename = setup_asset["name"]
    filepath = UPDATE_DIR / filename
    
    print(f"  Datei: {filename}")
    print(f"  Größe: {setup_asset['size'] / 1024 / 1024:.1f} MB")
    print(f"  Download wird durchgeführt...\n")
    
    try:
        def download_progress(block_num, block_size, total_size):
            downloaded = block_num * block_size
            percent = min(downloaded * 100 // total_size, 100)
            print(f"\r  Fortschritt: {percent}% ", end="", flush=True)
        
        urlretrieve(url, filepath, download_progress)
        print("\n\n  ✓ Download abgeschlossen")
        return filepath
        
    except Exception as e:
        print(f"\n  ✗ Fehler beim Download: {e}")
        return None

def create_backup():
    """Erstelle Backup der aktuellen Version"""
    print(f"\n{'='*60}")
    print(f"  BACKUP")
    print(f"{'='*60}\n")
    
    BACKUP_DIR.mkdir(exist_ok=True)
    
    # Backup-Ordner mit Zeitstempel
    timestamp = __import__("datetime").datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = BACKUP_DIR / f"backup_{timestamp}"
    
    app_dir = Path("C:/Program Files/KIFF LangChain Agent")
    
    if app_dir.exists():
        print(f"  Backup-Pfad: {backup_path}")
        print(f"  Quelle: {app_dir}")
        print(f"  Backup wird erstellt...\n")
        
        try:
            shutil.copytree(app_dir, backup_path)
            print(f"  ✓ Backup erstellt")
            return backup_path
        except Exception as e:
            print(f"  ✗ Fehler beim Backup: {e}")
            return None
    else:
        print(f"  ⚠ App-Verzeichnis nicht gefunden: {app_dir}")
        return None

def install_update(installer_path):
    """Installiere Update"""
    print(f"\n{'='*60}")
    print(f"  INSTALLATION")
    print(f"{'='*60}\n")
    
    print(f"  Installer: {installer_path}")
    print(f"  Status: Wird ausgeführt...\n")
    
    try:
        # Starte Installer (erfordert Admin)
        subprocess.Popen([str(installer_path)], shell=True)
        
        print(f"  ✓ Installer gestartet")
        print(f"  Bitte folgen Sie den Anweisungen auf dem Bildschirm")
        
        return True
        
    except Exception as e:
        print(f"  ✗ Fehler beim Starten des Installers: {e}")
        return False

def update_version_file(version_str):
    """Aktualisiere Version-Datei"""
    data = {
        "version": version_str,
        "last_updated": __import__("datetime").datetime.now().isoformat()
    }
    
    with open(CURRENT_VERSION_FILE, "w") as f:
        json.dump(data, f, indent=2)

def show_release_notes(release):
    """Zeige Release-Notes"""
    print(f"\n{'='*60}")
    print(f"  RELEASE NOTES")
    print(f"{'='*60}\n")
    
    print(release.get("body", "Keine Notizen verfügbar"))
    print()

def main():
    """Hauptprogramm"""
    
    print("\n╔" + "="*58 + "╗")
    print("║" + "  KIFF LangChain - Auto Updater".center(58) + "║")
    print("╚" + "="*58 + "╝")
    
    # Überprüfe auf Updates
    release = check_for_updates()
    
    if not release:
        input("\nDrücke ENTER um zu beenden...")
        return 0
    
    # Zeige Release-Notes
    show_release_notes(release)
    
    # Benutzer fragt
    response = input("  Update jetzt installieren? (j/n): ").lower()
    
    if response != "j":
        print("\n  Abgebrochen.")
        return 0
    
    # Erstelle Backup
    backup_path = create_backup()
    
    # Download
    installer_path = download_update(release)
    
    if not installer_path:
        print("\n  ✗ Update fehlgeschlagen")
        if backup_path:
            response = input("\n  Möchtest du das Backup wiederherstellen? (j/n): ")
            if response.lower() == "j":
                print(f"  Restoring {backup_path}...")
        return 1
    
    # Beende laufende Prozesse
    print(f"\n{'='*60}")
    print(f"  VORBEREITUNG")
    print(f"{'='*60}\n")
    
    print("  Stoppe laufende Prozesse...\n")
    subprocess.run(["taskkill", "/IM", "KIFF LangChain Agent.exe", "/F"], 
                   capture_output=True)
    subprocess.run(["taskkill", "/IM", "llama-server.exe", "/F"], 
                   capture_output=True)
    
    import time
    time.sleep(1)
    
    # Installiere Update
    if install_update(installer_path):
        print(f"\n{'='*60}")
        print(f"  FERTIG")
        print(f"{'='*60}\n")
        print("  ✓ Update wird installiert")
        print("  Die Anwendung wird neu gestartet...\n")
        
        update_version_file(release["tag_name"].lstrip("v"))
        return 0
    else:
        print("\n  ✗ Installation fehlgeschlagen")
        if backup_path:
            print(f"  Backup verfügbar unter: {backup_path}")
        return 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n  Abgebrochen.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n  ✗ Fehler: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
