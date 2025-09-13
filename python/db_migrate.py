#!/usr/bin/env python3
"""
Database Migration CLI Tool
A secure command-line tool for managing database migrations and schema changes.
"""

import sys
import os
import argparse
import yaml
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

# Add utils to path
sys.path.append(str(Path(__file__).parent / "utils"))
from db_connection import SecureDBConnection

class DatabaseMigrator:
    """Main database migration manager"""
    
    def __init__(self, config_file: str = "config/database.yaml"):
        self.config_file = config_file
        self.config = self._load_config()
        self.migrations_dir = Path(self.config.get('migrations', {}).get('directory', 'sql/migrations'))
        self.migrations_table = self.config.get('migrations', {}).get('table', 'schema_migrations')
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        try:
            with open(self.config_file, 'r') as file:
                return yaml.safe_load(file)
        except Exception as e:
            print(f"Error loading config: {e}")
            return {}
    
    def init(self) -> bool:
        """Initialize migration system"""
        print("🔄 Initializing migration system...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Create migrations directory if it doesn't exist
            self.migrations_dir.mkdir(exist_ok=True)
            
            # Check if migration table exists
            result = db.execute_query(f"SHOW TABLES LIKE '{self.migrations_table}'")
            if not result:
                print("✅ Migration system initialized successfully")
                return True
            else:
                print("✅ Migration system already initialized")
                return True
    
    def migrate(self) -> bool:
        """Apply all pending migrations"""
        print("🔄 Applying migrations...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Get applied migrations
            applied_migrations = self._get_applied_migrations(db)
            
            # Get available migration files
            migration_files = self._get_migration_files()
            
            # Apply pending migrations
            pending_migrations = [f for f in migration_files if f not in applied_migrations]
            
            if not pending_migrations:
                print("✅ No pending migrations")
                return True
            
            for migration_file in pending_migrations:
                print(f"  📄 Applying {migration_file}...")
                success = db.execute_file(str(self.migrations_dir / migration_file))
                if success:
                    # Record migration
                    self._record_migration(db, migration_file, "Applied successfully")
                    print(f"  ✅ {migration_file} applied successfully")
                else:
                    print(f"  ❌ {migration_file} failed")
                    return False
            
            print(f"✅ Applied {len(pending_migrations)} migrations")
            return True
    
    def status(self) -> bool:
        """Show migration status"""
        print("📊 Migration Status")
        print("=" * 50)
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Get applied migrations
            applied_migrations = self._get_applied_migrations(db)
            
            # Get available migration files
            migration_files = self._get_migration_files()
            
            print(f"Applied migrations: {len(applied_migrations)}")
            for migration in applied_migrations:
                print(f"  ✅ {migration}")
            
            print(f"\nAvailable migrations: {len(migration_files)}")
            for migration in migration_files:
                status = "✅ Applied" if migration in applied_migrations else "⏳ Pending"
                print(f"  {status} {migration}")
            
            return True
    
    def add_table(self, name: str, columns: str, datatypes: str, constraints: str = "") -> bool:
        """Add a new table via migration"""
        print(f"🔄 Creating table '{name}'...")
        
        # Parse columns and datatypes
        column_list = [col.strip() for col in columns.split(',')]
        datatype_list = [dt.strip() for dt in datatypes.split(',')]
        
        if len(column_list) != len(datatype_list):
            print("❌ Number of columns and datatypes must match")
            return False
        
        # Generate migration file
        migration_number = self._get_next_migration_number()
        migration_file = f"{migration_number:03d}_add_{name}_table.sql"
        
        # Create migration content
        migration_content = self._generate_table_migration(name, column_list, datatype_list, constraints)
        
        # Write migration file
        migration_path = self.migrations_dir / migration_file
        with open(migration_path, 'w') as f:
            f.write(migration_content)
        
        print(f"✅ Created migration: {migration_file}")
        print(f"📄 Migration file: {migration_path}")
        
        return True
    
    def seed(self) -> bool:
        """Seed database with sample data"""
        print("🌱 Seeding database...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Check if seed data file exists
            seed_file = Path("sql/seeds/sample_data.sql")
            if not seed_file.exists():
                print("❌ Seed data file not found: seeds/sample_data.sql")
                return False
            
            success = db.execute_file(str(seed_file))
            if success:
                print("✅ Database seeded successfully")
                return True
            else:
                print("❌ Seeding failed")
                return False
    
    def validate(self) -> bool:
        """Validate database schema"""
        print("🔍 Validating database schema...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Check required tables
            required_tables = ['authors', 'books', 'publishers']
            result = db.execute_query("SHOW TABLES")
            existing_tables = [table['Tables_in_publishing_db'] for table in result] if result else []
            
            print("📋 Table Validation:")
            all_valid = True
            for table in required_tables:
                if table in existing_tables:
                    print(f"  ✅ {table}")
                else:
                    print(f"  ❌ {table} - Missing")
                    all_valid = False
            
            # Check foreign key constraints
            print("\n🔗 Foreign Key Validation:")
            fk_result = db.execute_query("""
                SELECT 
                    TABLE_NAME,
                    COLUMN_NAME,
                    CONSTRAINT_NAME,
                    REFERENCED_TABLE_NAME,
                    REFERENCED_COLUMN_NAME
                FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
                WHERE REFERENCED_TABLE_NAME IS NOT NULL
                AND TABLE_SCHEMA = 'publishing_db'
            """)
            
            if fk_result:
                for fk in fk_result:
                    print(f"  ✅ {fk['TABLE_NAME']}.{fk['COLUMN_NAME']} -> {fk['REFERENCED_TABLE_NAME']}.{fk['REFERENCED_COLUMN_NAME']}")
            else:
                print("  ⚠️  No foreign keys found")
            
            if all_valid:
                print("✅ Schema validation passed")
                return True
            else:
                print("❌ Schema validation failed")
                return False
    
    def reset(self) -> bool:
        """Reset database to clean state"""
        print("🔄 Resetting database...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Drop all tables
            tables = ['books', 'publishers', 'authors', 'schema_migrations']
            for table in tables:
                db.execute_query(f"DROP TABLE IF EXISTS {table}")
            
            print("✅ Database reset completed")
            return True
    
    def _get_applied_migrations(self, db: SecureDBConnection) -> List[str]:
        """Get list of applied migrations"""
        result = db.execute_query(f"SELECT version FROM {self.migrations_table} ORDER BY version")
        return [row['version'] for row in result] if result else []
    
    def _get_migration_files(self) -> List[str]:
        """Get list of available migration files"""
        if not self.migrations_dir.exists():
            return []
        
        migration_files = []
        for file in self.migrations_dir.glob("*.sql"):
            migration_files.append(file.name)
        
        return sorted(migration_files)
    
    def _get_next_migration_number(self) -> int:
        """Get next migration number"""
        migration_files = self._get_migration_files()
        if not migration_files:
            return 1
        
        # Extract numbers from existing files
        numbers = []
        for file in migration_files:
            try:
                num = int(file.split('_')[0])
                numbers.append(num)
            except (ValueError, IndexError):
                continue
        
        return max(numbers) + 1 if numbers else 1
    
    def _record_migration(self, db: SecureDBConnection, version: str, description: str):
        """Record migration in tracking table"""
        db.execute_query(
            f"INSERT INTO {self.migrations_table} (version, description) VALUES (%s, %s)",
            (version, description)
        )
    
    def _generate_table_migration(self, name: str, columns: List[str], datatypes: List[str], constraints: str) -> str:
        """Generate table creation migration"""
        migration_number = self._get_next_migration_number()
        migration_content = f"""-- Migration: Add {name} table
-- Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

USE publishing_db;

CREATE TABLE IF NOT EXISTS {name} (
"""
        
        # Add columns
        for i, (col, dtype) in enumerate(zip(columns, datatypes)):
            migration_content += f"    {col} {dtype}"
            if i < len(columns) - 1:
                migration_content += ","
            migration_content += "\n"
        
        migration_content += f""") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Record migration
INSERT INTO schema_migrations (version, description) 
VALUES ('{migration_number:03d}_add_{name}_table', 'Add {name} table')
ON DUPLICATE KEY UPDATE 
    description = VALUES(description),
    applied_at = CURRENT_TIMESTAMP;
"""
        
        return migration_content

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Database Migration CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python db-migrate.py init                    # Initialize migration system
  python db-migrate.py migrate                 # Apply all pending migrations
  python db-migrate.py status                  # Show migration status
  python db-migrate.py add-table --name "genre" --columns "id,name,description" --datatypes "INT,VARCHAR(100),TEXT"
  python db-migrate.py seed                    # Seed database with sample data
  python db-migrate.py validate                # Validate database schema
  python db-migrate.py reset                   # Reset database to clean state
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Init command
    subparsers.add_parser('init', help='Initialize migration system')
    
    # Migrate command
    subparsers.add_parser('migrate', help='Apply all pending migrations')
    
    # Status command
    subparsers.add_parser('status', help='Show migration status')
    
    # Add-table command
    add_table_parser = subparsers.add_parser('add-table', help='Create new table migration')
    add_table_parser.add_argument('--name', required=True, help='Table name')
    add_table_parser.add_argument('--columns', required=True, help='Comma-separated column names')
    add_table_parser.add_argument('--datatypes', required=True, help='Comma-separated data types')
    add_table_parser.add_argument('--constraints', help='Additional constraints')
    
    # Seed command
    subparsers.add_parser('seed', help='Seed database with sample data')
    
    # Validate command
    subparsers.add_parser('validate', help='Validate database schema')
    
    # Reset command
    subparsers.add_parser('reset', help='Reset database to clean state')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Initialize migrator
    migrator = DatabaseMigrator()
    
    # Execute command
    try:
        if args.command == 'init':
            success = migrator.init()
        elif args.command == 'migrate':
            success = migrator.migrate()
        elif args.command == 'status':
            success = migrator.status()
        elif args.command == 'add-table':
            success = migrator.add_table(args.name, args.columns, args.datatypes, args.constraints or "")
        elif args.command == 'seed':
            success = migrator.seed()
        elif args.command == 'validate':
            success = migrator.validate()
        elif args.command == 'reset':
            success = migrator.reset()
        else:
            print(f"Unknown command: {args.command}")
            return 1
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
        return 1
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
