"""
test_llama_startup.py
Testet den Start von llama.cpp Server mit allen Modellen
"""

import sys
from pathlib import Path

# Füge src zu Python Path hinzu
sys.path.insert(0, str(Path(__file__).parent))

from src.server_manager_kiff import ServerManager
import time

def test_server_startup():
    """Test llama.cpp Server Startup"""
    print("\n" + "="*60)
    print("TEST: llama.cpp Server Startup")
    print("="*60 + "\n")
    
    try:
        sm = ServerManager()
        print("[1] ServerManager initialisiert ✓")
        
        # Test Modell-Registry
        default_model = sm.model_registry.get_default_model()
        print(f"[2] Default Model: {default_model} ✓")
        
        # Validiere Modell-Pfade
        if sm.model_registry.validate_model_paths(default_model):
            print(f"[3] Modell-Pfade validiert ✓")
        else:
            print(f"[3] ERROR: Modell-Pfade nicht gültig ✗")
            return False
        
        # Starte llama.cpp
        print(f"\n[4] Starte llama-server mit Modell '{default_model}'...")
        if sm.start_llama_server(default_model):
            print(f"[4] llama-server gestartet ✓")
            
            # Warte kurz
            print(f"\n[5] Prüfe Server-Gesundheit...")
            time.sleep(2)
            
            # Health-Check
            if sm.is_healthy():
                print(f"[5] Server antwortet auf Health-Check ✓")
                print(f"\n✅ ALL TESTS PASSED!")
                print(f"   Streamlit UI: http://localhost:8501")
                print(f"   llama-server: http://localhost:8080/health")
                return True
            else:
                print(f"[5] Server antwortet NICHT auf Health-Check ✗")
                print(f"\nTroubleshooting:")
                print(f"  1. Überprüfe: http://localhost:8080/health")
                print(f"  2. Überprüfe Logs mit: Get-Process llama-server | Select-Object *")
                print(f"  3. Port 8080 möglicherweise belegt - überprüfe mit: netstat -ano | findstr :8080")
                return False
        else:
            print(f"[4] ERROR: llama-server konnte nicht gestartet werden ✗")
            return False
            
    except Exception as e:
        print(f"❌ FEHLER: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_server_startup()
    sys.exit(0 if success else 1)
