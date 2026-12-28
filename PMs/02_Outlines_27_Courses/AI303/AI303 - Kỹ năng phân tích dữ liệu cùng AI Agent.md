"""
scripts/check_environment.py — Pre-flight Environment & Prerequisites Checker.
Verifies Python version, Node.js, FFmpeg, required Python packages, and .env configuration
before running expensive Multi-Agent pipelines.
"""

import sys
import os
import subprocess
from pathlib import Path

def check_python_version() -> bool:
    print("[1/5] Checking Python Version...")
    v = sys.version_info
    if v.major < 3 or (v.major == 3 and v.minor < 10):
        print(f"  [FAIL] Python 3.10+ required. Current: {v.major}.{v.minor}.{v.micro}")
        return False
    print(f"  [OK] Python {v.major}.{v.minor}.{v.micro}")
    return True

def check_python_packages() -> bool:
    print("[2/5] Checking Required Python Packages...")
    required = ["jinja2", "google.generativeai", "bs4", "openpyxl", "dotenv"]
    missing = []
    for pkg in required:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)
    if missing:
        print(f"  [FAIL] Missing Python packages: {', '.join(missing)}")
        print("