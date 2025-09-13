# Containerized Database with Seeding and Migration

A minimal, production-ready database container setup using Docker Compose, modeling a simplified publishing domain with MySQL and a custom Python CLI migration tool.

## 🚀 Quick Start

### Prerequisites
- Docker Desktop (running)
- Python 3.9+ (for local development)
- Git

### 1. Clone and Setup
```bash
git clone <repository-url>
cd db_container_sample_1
```

### 2. Environment Setup
```bash
# Generate secure environment file
python setup-environment.py

# Start the database
docker-compose up -d
```

### 3. Initialize Database
```bash
# Initialize migration system
python db-migrate.py init

# Apply initial schema
python db-migrate.py migrate

# Seed with sample data
python db-migrate.py seed
```

### 4. Verify Setup
```bash
# Validate database schema
python db-migrate.py validate

# Check migration status
python db-migrate.py status
```

## 📋 Features

### Core Functionality
- **SQL Database**: MySQL 8.0 container with persistent storage
- **Three Core Entities**: Author, Book, Publisher with proper relationships
- **Schema Migration**: Custom Python CLI tool for database schema management
- **Data Seeding**: Realistic sample data with referential integrity
- **Validation**: Comprehensive schema and data integrity validation

### Advanced Features
- **Many-to-Many Relationships**: Books ↔ Genres with junction table
- **Migration Tracking**: Version-controlled schema changes
- **Error Handling**: Robust error recovery and validation
- **Security**: Environment-based credential management
- **Containerization**: Fully containerized with Docker Compose

## 🛠️ CLI Commands

### Database Management
```bash
# Initialize migration system
python db-migrate.py init

# Apply pending migrations
python db-migrate.py migrate

# Show migration status
python db-migrate.py status

# Validate database schema
python db-migrate.py validate

# Reset database (clears all data)
python db-migrate.py reset

# Reset and reseed in one command
python db-migrate.py reset --reseed
```

### Data Seeding
```bash
# Seed database with sample data
python db-migrate.py seed

# Force overwrite existing data
python db-migrate.py seed --force
```

### Table Creation
```bash
# Create new table via migration
python db-migrate.py add-table --name "table_name" --columns "col1,col2,col3" --datatypes "INT,VARCHAR(100),TEXT"

# Example: Create genre table
python db-migrate.py add-table --name "genre" --columns "id,name,description" --datatypes "INT,VARCHAR(100),TEXT"
```

## 🏗️ Project Structure

```
db_container_sample_1/
├── docker-compose.yml              # Main orchestration
├── Dockerfile                      # Migration service container
├── requirements.txt                # Python dependencies
├── .env.example                   # Environment template
├── README.md                      # This file
│
├── python/                        # Python application code
│   ├── db_migrate.py              # Main CLI tool
│   ├── utils/
│   │   └── db_connection.py       # Database connection utility
│   └── scripts/
│       ├── setup_environment.py   # Environment setup
│       └── secure_migrate.py      # Secure migration runner
│
├── sql/                           # SQL files and migrations
│   ├── migrations/                # Schema migration files
│   │   ├── 001_create_schema.sql
│   │   ├── 003_add_genre_table.sql
│   │   └── 004_add_book_genres_table.sql
│   └── seeds/
│       └── sample_data.sql        # Sample data
│
├── config/                        # Configuration files
│   └── database.yaml
│
└── Docs/                          # Documentation
    ├── ProblemDefinition.md
    ├── FeasibilityStudy.md
    └── ImplementationPlan.md
```

## 🗄️ Database Schema

### Core Tables

#### Authors
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `name` (VARCHAR(255), NOT NULL)
- `country` (VARCHAR(100), NOT NULL)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### Publishers
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `name` (VARCHAR(255), NOT NULL)
- `city` (VARCHAR(100), NOT NULL)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### Books
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `title` (VARCHAR(500), NOT NULL)
- `publication_year` (INT, CHECK constraint: 1000-2030)
- `author_id` (INT, FOREIGN KEY → authors.id)
- `publisher_id` (INT, FOREIGN KEY → publishers.id)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

### Migration Tables

#### Genre
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `name` (VARCHAR(100), NOT NULL, UNIQUE)
- `description` (TEXT)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### Book_Genres (Junction Table)
- `book_id` (INT, FOREIGN KEY → books.id)
- `genre_id` (INT, FOREIGN KEY → genre.id)
- `created_at` (TIMESTAMP)
- PRIMARY KEY (book_id, genre_id)

## 🔧 Configuration

### Environment Variables
Create a `.env` file from `.env.example`:
```bash
# Database Configuration
MYSQL_ROOT_PASSWORD=your_secure_root_password_here
MYSQL_DATABASE=publishing_db
MYSQL_USER=app_user
MYSQL_PASSWORD=your_secure_app_password_here

# Application Configuration
DB_HOST=mysql
DB_PORT=3306
DB_NAME=publishing_db
DB_USER=app_user
DB_PASSWORD=your_secure_app_password_here
```

### Database Configuration
The `config/database.yaml` file contains database connection settings and migration parameters.

## 🧪 Testing

### Validation
```bash
# Comprehensive schema validation
python db-migrate.py validate
```

### Sample Data
The system includes realistic sample data:
- **10 Authors** from different countries
- **8 Publishers** from various cities
- **32 Books** with proper relationships
- **8 Genres** with many-to-many relationships

## 🚨 Troubleshooting

### Common Issues

#### Docker Container Not Running
```bash
# Check if Docker Desktop is running
docker ps

# Start the database
docker-compose up -d
```

#### Database Connection Issues
```bash
# Check container status
docker-compose ps

# View container logs
docker-compose logs mysql
```

#### Migration Errors
```bash
# Check migration status
python db-migrate.py status

# Reset and start fresh
python db-migrate.py reset --reseed
```

#### Permission Issues
```bash
# Make scripts executable (Linux/Mac)
chmod +x db-migrate.py setup-environment.py secure-migrate.py
```

### Reset Everything
```bash
# Stop containers
docker-compose down

# Remove volumes (WARNING: deletes all data)
docker-compose down -v

# Start fresh
docker-compose up -d
python db-migrate.py init
python db-migrate.py migrate
python db-migrate.py seed
```

## 🔒 Security

- **Environment Variables**: All credentials stored in `.env` file
- **Secure Passwords**: Auto-generated strong passwords
- **Database Isolation**: Containerized database with network isolation
- **No Hardcoded Credentials**: All sensitive data externalized

## 📚 Development

### Adding New Tables
```bash
# Create migration for new table
python db-migrate.py add-table --name "new_table" --columns "id,name" --datatypes "INT,VARCHAR(100)"

# Apply migration
python db-migrate.py migrate
```

### Adding Sample Data
1. Create SQL file in `sql/seeds/`
2. Use `python db-migrate.py seed` to apply

### Custom Migrations
1. Create SQL file in `sql/migrations/` with format: `XXX_description.sql`
2. Use `python db-migrate.py migrate` to apply

## 🎯 Requirements Met

### Core Requirements ✅
- [x] SQL-based database (MySQL)
- [x] Three entities: Author, Book, Publisher
- [x] Initial schema with relationships
- [x] Seed process for sample data
- [x] Schema migration capability
- [x] Docker Compose orchestration

### Quality Requirements ✅
- [x] Predictable and repeatable deployments
- [x] Schema validation process
- [x] Fully containerized solution
- [x] Comprehensive error handling

## 📄 License

This project is part of a database containerization demonstration.

## 🤝 Contributing

This is a demonstration project. For production use, consider:
- Adding rollback capabilities
- Implementing backup/restore
- Adding monitoring and logging
- Creating CI/CD pipelines

---

**Built with ❤️ using MySQL, Python, and Docker**