#!/usr/bin/env python3
"""
Environment Setup Script - Main Entry Point
Delegates to the setup script in the python package.
"""

import sys
from pathlib import Path

# Add python directory to path
sys.path.insert(0, str(Path(__file__).parent / "python"))

# Import and run the setup script
from scripts.setup_environment import main

if __name__ == "__main__":
    main()
