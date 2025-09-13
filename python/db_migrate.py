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
    """
    Main database migration manager.
    
    Provides comprehensive database management capabilities including:
    - Schema migration tracking and application
    - Data seeding and validation
    - Table creation via CLI commands
    - Database reset and maintenance operations
    
    Attributes:
        config (dict): Database configuration loaded from YAML
        migrations_dir (Path): Directory containing migration files
        seeds_dir (Path): Directory containing seed files
    """
    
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
        """
        Initialize the migration system.
        
        Creates the schema_migrations table if it doesn't exist and sets up
        the migration tracking system.
        
        Returns:
            bool: True if initialization successful, False otherwise
        """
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
        """
        Apply all pending migrations.
        
        Scans the migrations directory for unapplied migration files and
        executes them in order. Records successful migrations in the
        schema_migrations table.
        
        Returns:
            bool: True if all migrations applied successfully, False otherwise
        """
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
        print(f"Creating table '{name}'...")
        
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
    
    def seed(self, force: bool = False) -> bool:
        """Seed database with sample data"""
        print("Seeding database with sample data...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Check if seed data file exists
            seed_file = Path("sql/seeds/sample_data.sql")
            if not seed_file.exists():
                print("❌ Seed data file not found: sql/seeds/sample_data.sql")
                return False
            
            # Check if data already exists (unless force is True)
            if not force:
                author_count = db.execute_query("SELECT COUNT(*) FROM authors")
                publisher_count = db.execute_query("SELECT COUNT(*) FROM publishers")
                book_count = db.execute_query("SELECT COUNT(*) FROM books")
                
                if author_count and publisher_count and book_count:
                    author_count = author_count[0]['COUNT(*)'] if isinstance(author_count, list) else author_count
                    publisher_count = publisher_count[0]['COUNT(*)'] if isinstance(publisher_count, list) else publisher_count
                    book_count = book_count[0]['COUNT(*)'] if isinstance(book_count, list) else book_count
                    
                    if author_count > 0 or publisher_count > 0 or book_count > 0:
                        print("⚠️  Database already contains data:")
                        print(f"   Authors: {author_count}, Publishers: {publisher_count}, Books: {book_count}")
                        print("   Use --force flag to overwrite existing data")
                        return False
            
            print("📄 Executing seed file...")
            success = db.execute_file(str(seed_file))
            
            if success:
                # Verify seeding was successful
                author_count = db.execute_query("SELECT COUNT(*) FROM authors")
                publisher_count = db.execute_query("SELECT COUNT(*) FROM publishers")
                book_count = db.execute_query("SELECT COUNT(*) FROM books")
                
                if author_count and publisher_count and book_count:
                    author_count = author_count[0]['COUNT(*)'] if isinstance(author_count, list) else author_count
                    publisher_count = publisher_count[0]['COUNT(*)'] if isinstance(publisher_count, list) else publisher_count
                    book_count = book_count[0]['COUNT(*)'] if isinstance(book_count, list) else book_count
                    
                    print("✅ Database seeded successfully!")
                    print(f"   📚 Authors: {author_count}")
                    print(f"   🏢 Publishers: {publisher_count}")
                    print(f"   📖 Books: {book_count}")
                    return True
                else:
                    print("❌ Failed to verify seeding results")
                    return False
            else:
                print("❌ Failed to seed database")
                return False
    
    def validate(self) -> bool:
        """Validate database schema"""
        print("Validating database schema...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Check required tables
            required_tables = ['authors', 'books', 'publishers', 'schema_migrations']
            result = db.execute_query("SHOW TABLES")
            if result:
                # Handle both dictionary and tuple results
                if isinstance(result[0], dict):
                    existing_tables = [table['Tables_in_publishing_db'] for table in result]
                else:
                    existing_tables = [table[0] for table in result]
            else:
                existing_tables = []
            
            print("📋 Table Validation:")
            all_valid = True
            for table in required_tables:
                if table in existing_tables:
                    print(f"  ✅ {table}")
                else:
                    print(f"  ❌ {table} - Missing")
                    all_valid = False
            
            # Check optional tables (migrations)
            optional_tables = ['genre', 'book_genres']
            print("\n📋 Optional Tables (Migrations):")
            for table in optional_tables:
                if table in existing_tables:
                    print(f"  ✅ {table} (migration applied)")
                else:
                    print(f"  ⚠️  {table} (not migrated yet)")
            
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
            
            # Check data integrity
            print("\n📊 Data Integrity Validation:")
            
            # Check for orphaned books (books without valid authors)
            orphaned_books = db.execute_query("""
                SELECT COUNT(*) as count FROM books b 
                LEFT JOIN authors a ON b.author_id = a.id 
                WHERE a.id IS NULL
            """)
            orphaned_count = orphaned_books[0]['count'] if orphaned_books else 0
            if orphaned_count > 0:
                print(f"  ❌ Found {orphaned_count} books with invalid author_id")
                all_valid = False
            else:
                print("  ✅ All books have valid authors")
            
            # Check for orphaned books (books without valid publishers)
            orphaned_publishers = db.execute_query("""
                SELECT COUNT(*) as count FROM books b 
                LEFT JOIN publishers p ON b.publisher_id = p.id 
                WHERE p.id IS NULL
            """)
            orphaned_pub_count = orphaned_publishers[0]['count'] if orphaned_publishers else 0
            if orphaned_pub_count > 0:
                print(f"  ❌ Found {orphaned_pub_count} books with invalid publisher_id")
                all_valid = False
            else:
                print("  ✅ All books have valid publishers")
            
            # Check data counts
            print("\n📈 Data Counts:")
            tables_to_check = ['authors', 'books', 'publishers']
            for table in tables_to_check:
                if table in existing_tables:
                    count_result = db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
                    count = count_result[0]['count'] if count_result else 0
                    print(f"  📚 {table}: {count} records")
            
            # Check migration status
            if 'schema_migrations' in existing_tables:
                migration_result = db.execute_query("SELECT COUNT(*) as count FROM schema_migrations")
                migration_count = migration_result[0]['count'] if migration_result else 0
                print(f"  📝 Applied migrations: {migration_count}")
            
            if all_valid:
                print("\n🎉 Schema validation PASSED - All checks successful!")
                return True
            else:
                print("\n❌ Schema validation FAILED - Issues found!")
                return False
    
    def reset(self, reseed: bool = False) -> bool:
        """Reset database to clean state"""
        print("Resetting database...")
        
        with SecureDBConnection() as db:
            if not db.connection or not db.connection.is_connected():
                print("❌ Database connection failed")
                return False
            
            # Clear all data from tables (preserving schema)
            cursor = db.connection.cursor()
            
            try:
                # Disable foreign key checks temporarily
                cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
                
                # Clear data from tables in reverse order (respecting foreign keys)
                tables = ['books', 'authors', 'publishers']
                for table in tables:
                    cursor.execute(f"DELETE FROM {table}")
                    cursor.execute(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
                    print(f"   Cleared table: {table}")
                
                # Re-enable foreign key checks
                cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
                
                db.connection.commit()
                print("✅ Database cleared successfully")
                
                # Reseed if requested
                if reseed:
                    print("🌱 Reseeding database...")
                    cursor.close()  # Close cursor before calling seed
                    success = self.seed(force=True)
                    if success:
                        print("✅ Database reset and reseeded successfully")
                        return True
                    else:
                        print("❌ Database reset but reseeding failed")
                        return False
                else:
                    print("💡 Run 'python db-migrate.py seed' to add sample data")
                    print("💡 Run 'python db-migrate.py reset --reseed' to reset and reseed in one command")
                    return True
                    
            except Exception as e:
                print(f"❌ Error during reset: {e}")
                db.connection.rollback()
                return False
            finally:
                cursor.close()
    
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
    seed_parser = subparsers.add_parser('seed', help='Seed database with sample data')
    seed_parser.add_argument('--force', action='store_true', 
                           help='Force seeding even if data already exists')
    
    # Validate command
    subparsers.add_parser('validate', help='Validate database schema')
    
    # Reset command
    reset_parser = subparsers.add_parser('reset', help='Reset database to clean state')
    reset_parser.add_argument('--reseed', action='store_true', 
                            help='Reseed database after clearing data')
    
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
            success = migrator.seed(force=args.force)
        elif args.command == 'validate':
            success = migrator.validate()
        elif args.command == 'reset':
            success = migrator.reset(reseed=args.reseed)
        else:
            print(f"Unknown command: {args.command}")
            return 1
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
