#!/usr/bin/env python3
"""
Secure Migration Script
Runs migrations without exposing credentials in command line
"""

import sys
import os
from pathlib import Path

# Add utils to path
sys.path.append(str(Path(__file__).parent.parent / "utils"))

from db_connection import SecureDBConnection

def run_migration(migration_file: str):
    """Run a specific migration file securely"""
    print(f"🔄 Running migration: {migration_file}")
    
    with SecureDBConnection() as db:
        if db.connection and db.connection.is_connected():
            success = db.execute_file(migration_file)
            if success:
                print(f"✅ Migration {migration_file} completed successfully")
                return True
            else:
                print(f"❌ Migration {migration_file} failed")
                return False
        else:
            print("❌ Database connection failed")
            return False

def main():
    """Main migration function"""
    if len(sys.argv) != 2:
        print("Usage: python secure_migrate.py <migration_file>")
        sys.exit(1)
    
    migration_file = sys.argv[1]
    
    if not Path(migration_file).exists():
        print(f"❌ Migration file not found: {migration_file}")
        sys.exit(1)
    
    success = run_migration(migration_file)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
