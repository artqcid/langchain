#!/usr/bin/env python3
"""
simple_build.py - Einfacher Windows EXE Builder
Vereinfachte Version ohne Unicode-Probleme
"""

import subprocess
import sys
import shutil
from pathlib import Path

# UTF-8 Support
if sys.platform == "win32":
    import os
    os.environ['PYTHONIOENCODING'] = 'utf-8'

print("\n" + "="*60)
print("KIFF LangChain - Simple EXE Builder")
print("="*60 + "\n")

# Cleanup alte Builds
print("[1] Cleanup...")
shutil.rmtree("build_dist", ignore_errors=True)
shutil.rmtree("__pycache__", ignore_errors=True)
print("    OK\n")

# Create directories
print("[2] Setup...")
Path("build_dist").mkdir(exist_ok=True)
Path("deploy").mkdir(exist_ok=True)
print("    OK\n")

# Run PyInstaller
print("[3] Building EXE...")
print("    This may take a few minutes...\n")

cmd = [
    "pyinstaller",
    "--onedir",
    "--console",
    "--name", "KIFF LangChain Agent",
    "--distpath", "build_dist/dist",
    "--specpath", "build_dist/specs",
    "--workpath", "build_dist/work",
    "--hidden-import=streamlit",
    "--hidden-import=langchain",
    "--hidden-import=langchain_core",
    "--hidden-import=requests",
    "--hidden-import=pandas",
    "--hidden-import=openpyxl",
    "--hidden-import=pydantic",
    "streamlit_app_kiff.py"
]

result = subprocess.run(cmd)

if result.returncode != 0:
    print("\n    ERROR: Build failed")
    sys.exit(1)

print("    OK\n")

# Copy resources
print("[4] Copy resources...")
app_dir = Path("build_dist/dist/KIFF LangChain Agent")

for src in ["config", "scripts", "documents"]:
    src_path = Path(src)
    dst_path = app_dir / src
    if src_path.exists():
        shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
        print(f"    - {src}")

print("    OK\n")

# Create launcher
print("[5] Create launcher...")
launcher = app_dir / "start.bat"
launcher.write_text("""@echo off
cd /d "%~dp0"
streamlit run streamlit_app_kiff.py
""")
print("    OK\n")

# Create config
print("[6] Create config...")
import json
config = {
    "app": {"name": "KIFF LangChain Agent", "version": "1.0.0"},
    "system": {"os": "Windows 10/11", "ram_gb": 8, "disk_gb": 20},
    "ports": {"streamlit": 8501, "llama": 8080}
}
Path("deploy/deployment_config.json").write_text(json.dumps(config, indent=2))
print("    OK\n")

print("="*60)
print("BUILD SUCCESS!")
print("="*60)
print(f"\nLocation: {app_dir}")
print(f"To test:  {app_dir}/start.bat")
print()
