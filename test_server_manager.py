"""
test_server_manager.py

Quick Test für Server Manager
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.server_manager_kiff import ServerManager
from src.config.model_registry_kiff import ModelRegistry

print("[TEST] === Server Manager Test ===\n")

# Test 1: Model Registry
print("[TEST] 1. Model Registry...")
try:
    registry = ModelRegistry()
    print(f"  ✅ Models geladen")
    print(f"  - Verfügbare Modelle: {registry.get_available_models()}")
    print(f"  - Standard-Modell: {registry.get_default_model()}")
    
    config = registry.get_model_config("llama2")
    print(f"  - llama2 Config: GPU-Layers={config['gpu_layers']}, Context={config['context_size']}")
except Exception as e:
    print(f"  ❌ Error: {e}")

print()

# Test 2: Server Manager Initialisierung
print("[TEST] 2. Server Manager Init...")
try:
    manager = ServerManager()
    print(f"  ✅ Server Manager initialisiert")
    print(f"  - Current Model: {manager.get_current_model()}")
    print(f"  - Health Check URL: {manager.config['llama_server']['health_check_url']}")
except Exception as e:
    print(f"  ❌ Error: {e}")

print()

# Test 3: Health Check
print("[TEST] 3. Health Check (Server muss laufen!)...")
try:
    health = manager.is_healthy()
    print(f"  {'✅' if health else '⚠️'} Server-Status: {health}")
except Exception as e:
    print(f"  ❌ Error: {e}")

print("\n[TEST] === Tests abgeschlossen ===")
