#!/usr/bin/env python3
"""
Database Migration CLI Tool - Main Entry Point
Delegates to the main CLI tool in the python package.
"""

import sys
from pathlib import Path

# Add python directory to path
sys.path.insert(0, str(Path(__file__).parent / "python"))

# Import and run the main CLI tool
from db_migrate import main

if __name__ == "__main__":
    sys.exit(main())
