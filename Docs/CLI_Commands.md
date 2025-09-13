# CLI Commands Reference

This document provides comprehensive documentation for all CLI commands available in the database migration tool.

## Overview

The `db-migrate.py` script provides a complete database management interface with commands for initialization, migration, seeding, validation, and maintenance.

## Command Syntax

```bash
python db-migrate.py <command> [options]
```

## Available Commands

### 1. Initialize Migration System

**Command:** `init`

**Description:** Sets up the migration tracking system in the database.

**Usage:**
```bash
python db-migrate.py init
```

**What it does:**
- Creates the `schema_migrations` table if it doesn't exist
- Records the initial migration state
- Prepares the database for migration management

**Example Output:**
```
Initializing migration system...
✓ Database connection established successfully
✓ Migration system initialized successfully
```

### 2. Apply Migrations

**Command:** `migrate`

**Description:** Applies all pending migrations to the database.

**Usage:**
```bash
python db-migrate.py migrate
```

**What it does:**
- Scans the `sql/migrations/` directory for migration files
- Applies migrations that haven't been executed yet
- Records successful migrations in the tracking table
- Reports progress and any errors

**Example Output:**
```
Applying migrations...
✓ Database connection established successfully
  📄 Applying 001_create_schema.sql...
  ✅ 001_create_schema.sql applied successfully
  📄 Applying 003_add_genre_table.sql...
  ✅ 003_add_genre_table.sql applied successfully
✅ Applied 2 migrations
```

### 3. Show Migration Status

**Command:** `status`

**Description:** Displays the current migration status and applied migrations.

**Usage:**
```bash
python db-migrate.py status
```

**What it shows:**
- List of applied migrations
- Available migration files
- Migration tracking information

**Example Output:**
```
Migration Status
==================================================
✓ Database connection established successfully
Applied migrations: 4
  ✅ 001_create_schema.sql
  ✅ 003_add_genre_table.sql
  ✅ 004_add_book_genres_table.sql
  ✅ 005_add_test_table_table.sql

Available migrations: 4
  ✅ Applied 001_create_schema.sql
  ✅ Applied 003_add_genre_table.sql
  ✅ Applied 004_add_book_genres_table.sql
  ✅ Applied 005_add_test_table_table.sql
```

### 4. Add New Table

**Command:** `add-table`

**Description:** Creates a new table via migration file generation.

**Usage:**
```bash
python db-migrate.py add-table --name "table_name" --columns "col1,col2,col3" --datatypes "TYPE1,TYPE2,TYPE3" [--constraints "CONSTRAINT1,CONSTRAINT2"]
```

**Parameters:**
- `--name`: Name of the table to create
- `--columns`: Comma-separated list of column names
- `--datatypes`: Comma-separated list of data types
- `--constraints`: (Optional) Comma-separated list of constraints

**Examples:**
```bash
# Simple table
python db-migrate.py add-table --name "users" --columns "id,name,email" --datatypes "INT,VARCHAR(100),VARCHAR(255)"

# Table with constraints
python db-migrate.py add-table --name "products" --columns "id,name,price" --datatypes "INT,VARCHAR(100),DECIMAL(10,2)" --constraints "PRIMARY KEY,NOT NULL,CHECK(price > 0)"
```

**Example Output:**
```
Creating table 'users'...
✅ Created migration: 006_add_users_table.sql
📄 Migration file: sql\migrations\006_add_users_table.sql
```

### 5. Seed Database

**Command:** `seed`

**Description:** Populates the database with sample data.

**Usage:**
```bash
python db-migrate.py seed [--force]
```

**Options:**
- `--force`: Overwrite existing data without prompting

**What it does:**
- Executes the `sql/seeds/sample_data.sql` file
- Checks for existing data and warns if found
- Provides data count verification
- Ensures referential integrity

**Example Output:**
```
Seeding database with sample data...
✓ Database connection established successfully
📄 Executing seed file...
✅ Database seeded successfully!
   📚 Authors: 10
   🏢 Publishers: 8
   📖 Books: 32
```

### 6. Validate Database

**Command:** `validate`

**Description:** Performs comprehensive database schema and data validation.

**Usage:**
```bash
python db-migrate.py validate
```

**What it validates:**
- Required tables exist
- Table structures are correct
- Foreign key constraints are valid
- Data integrity (no orphaned records)
- Migration status
- Data counts

**Example Output:**
```
Validating database schema...
✓ Database connection established successfully
📋 Table Validation:
  ✅ authors
  ✅ books
  ✅ publishers
  ✅ schema_migrations

📋 Optional Tables (Migrations):
  ✅ genre (migration applied)
  ✅ book_genres (migration applied)

🔗 Foreign Key Validation:
  ✅ books.author_id -> authors.id
  ✅ books.publisher_id -> publishers.id

📊 Data Integrity Validation:
  ✅ All books have valid authors
  ✅ All books have valid publishers

📈 Data Counts:
  📚 authors: 10
  📚 books: 32
  📚 publishers: 8

📝 Applied migrations: 4

🎉 Schema validation PASSED - All checks successful!
```

### 7. Reset Database

**Command:** `reset`

**Description:** Resets the database to a clean state.

**Usage:**
```bash
python db-migrate.py reset [--reseed]
```

**Options:**
- `--reseed`: Automatically reseed the database after reset

**What it does:**
- Clears all data from tables (preserves schema)
- Resets auto-increment counters
- Optionally reseeds with sample data
- Maintains referential integrity during clearing

**Example Output:**
```
Resetting database...
✓ Database connection established successfully
   Cleared table: books
   Cleared table: authors
   Cleared table: publishers
✅ Database cleared successfully
💡 Run 'python db-migrate.py seed' to add sample data
💡 Run 'python db-migrate.py reset --reseed' to reset and reseed in one command
```

## Error Handling

### Common Error Scenarios

#### Database Connection Failed
```
❌ Database connection failed
```
**Solution:** Ensure Docker container is running and `.env` file is properly configured.

#### Migration File Not Found
```
❌ Migration file not found: sql/migrations/001_create_schema.sql
```
**Solution:** Check that migration files exist in the correct directory.

#### Foreign Key Constraint Error
```
✗ Query execution error: 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
```
**Solution:** Ensure parent records exist before inserting child records.

#### Table Already Exists
```
✗ Query execution error: 1050 (42S01): Table 'table_name' already exists
```
**Solution:** Check if table already exists or use `IF NOT EXISTS` in migration.

## Best Practices

### 1. Migration Workflow
```bash
# 1. Initialize (first time only)
python db-migrate.py init

# 2. Create new table
python db-migrate.py add-table --name "new_table" --columns "id,name" --datatypes "INT,VARCHAR(100)"

# 3. Apply migration
python db-migrate.py migrate

# 4. Validate changes
python db-migrate.py validate
```

### 2. Development Workflow
```bash
# Start fresh environment
docker-compose up -d
python db-migrate.py init
python db-migrate.py migrate
python db-migrate.py seed

# Make changes and test
python db-migrate.py validate

# Reset if needed
python db-migrate.py reset --reseed
```

### 3. Production Deployment
```bash
# Deploy with existing data
python db-migrate.py migrate
python db-migrate.py validate

# Deploy with fresh data
python db-migrate.py reset --reseed
python db-migrate.py validate
```

## Troubleshooting

### Debug Mode
For detailed error information, check the console output and database logs:
```bash
# Check Docker logs
docker-compose logs mysql

# Check migration status
python db-migrate.py status

# Validate schema
python db-migrate.py validate
```

### Recovery Procedures

#### Reset Everything
```bash
# Stop and remove containers
docker-compose down -v

# Start fresh
docker-compose up -d
python db-migrate.py init
python db-migrate.py migrate
python db-migrate.py seed
```

#### Fix Migration Issues
```bash
# Check what's applied
python db-migrate.py status

# Reset and reapply
python db-migrate.py reset
python db-migrate.py migrate
```

## Configuration

### Environment Variables
The CLI tool uses environment variables from the `.env` file:
- `DB_HOST`: Database host (default: localhost)
- `DB_PORT`: Database port (default: 3306)
- `DB_NAME`: Database name (default: publishing_db)
- `DB_USER`: Database user
- `DB_PASSWORD`: Database password

### Migration Files
- Location: `sql/migrations/`
- Naming: `XXX_description.sql` (e.g., `001_create_schema.sql`)
- Format: Standard SQL with migration tracking

### Seed Files
- Location: `sql/seeds/`
- Main file: `sample_data.sql`
- Format: INSERT statements with proper ordering

---

For more information, see the main [README.md](../README.md) file.
