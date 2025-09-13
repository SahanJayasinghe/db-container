#!/usr/bin/env python3
"""
Secure Migration Script - Main Entry Point
Delegates to the secure migration script in the python package.
"""

import sys
from pathlib import Path

# Add python directory to path
sys.path.insert(0, str(Path(__file__).parent / "python"))

# Import and run the secure migration script
from scripts.secure_migrate import main

if __name__ == "__main__":
    sys.exit(main())
