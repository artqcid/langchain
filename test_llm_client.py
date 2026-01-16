"""
test_llm_client.py

Quick Test für LLM Client
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.llm.llama_client_kiff import LlamaClientKiff

print("[TEST] === LLM Client Test ===\n")

# Test 1: Client Initialisierung
print("[TEST] 1. LLM Client Init...")
try:
    client = LlamaClientKiff(
        base_url="http://localhost:8080",
        temperature=0.1,
        max_tokens=256
    )
    print(f"  ✅ LLM Client initialisiert")
    print(f"  - Base URL: {client.base_url}")
    print(f"  - Temperature: {client.temperature}")
except Exception as e:
    print(f"  ❌ Error: {e}")

print()

# Test 2: Simple Completion Test (Server muss laufen!)
print("[TEST] 2. Completion Test (Server muss laufen!)...")
try:
    response = client._call("Hallo, wie heißt du?")
    print(f"  ✅ Response erhalten:")
    print(f"     {response[:100]}...")
except Exception as e:
    print(f"  ⚠️  Error (expected wenn Server nicht läuft): {e}")

print("\n[TEST] === Tests abgeschlossen ===")
