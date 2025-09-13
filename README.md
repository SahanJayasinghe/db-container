# Containerized Database with Seeding and Migration

A minimal database container setup using Docker Compose, modeling a simplified publishing domain with MySQL and a custom Python CLI migration tool.

## Overview

This project demonstrates a containerized database solution with:
- **Database**: MySQL 8.0
- **Migration Tool**: Custom Python CLI tool
- **Containerization**: Docker Compose
- **Domain**: Simplified publishing system (Authors, Books, Publishers)

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd db_container_sample_1
   ```

2. **Set up secure environment**
   ```bash
   python setup_environment.py
   ```

3. **Start the environment**
   ```bash
   docker-compose up -d
   ```

4. **Initialize and migrate the database**
   ```bash
   python db-migrate.py init
   python db-migrate.py migrate
   python db-migrate.py seed
   ```

4. **Add a new table (example)**
   ```bash
   python db-migrate.py add-table --name "genre" --columns "id,name,description" --datatypes "INT,VARCHAR(100),TEXT"
   ```

## Project Structure

```
/database-container-sample/
├── docker-compose.yml              # Main orchestration
├── Dockerfile                      # Migration service container
├── requirements.txt                # Python dependencies
├── .env.example                   # Environment template
├── README.md                      # Project documentation
│
├── python/                        # Python application code
│   ├── __init__.py
│   ├── db_migrate.py              # Main CLI tool
│   ├── utils/
│   │   ├── __init__.py
│   │   └── db_connection.py       # Database connection utility
│   └── scripts/
│       ├── __init__.py
│       ├── setup_environment.py   # Environment setup
│       └── secure_migrate.py      # Secure migration runner
│
├── sql/                           # SQL files and migrations
│   ├── migrations/
│   │   ├── 001_create_schema.sql
│   │   └── 002_add_genre_table.sql
│   └── seeds/
│       └── sample_data.sql        # (to be created)
│
├── config/                        # Configuration files
│   └── database.yaml
│
└── Docs/                          # Documentation
    ├── ProblemDefinition.md
    ├── FeasibilityStudy.md
    └── ImplementationPlan.md
```

## CLI Commands

- `python db-migrate.py init` - Initialize migration system
- `python db-migrate.py migrate` - Apply all pending migrations
- `python db-migrate.py seed` - Populate sample data
- `python db-migrate.py add-table` - Create new table migration
- `python db-migrate.py validate` - Validate schema integrity
- `python db-migrate.py reset` - Reset database to clean state
- `python db-migrate.py status` - Show migration status

## Requirements

- Docker and Docker Compose
- Python 3.8+
- MySQL 8.0 (via Docker)

## Documentation

- [Problem Definition](Docs/ProblemDefinition.md)
- [Feasibility Study](Docs/FeasibilityStudy.md)
- [Implementation Plan](Docs/ImplementationPlan.md)

## Status

🚧 **In Development** - Following the 8-day implementation plan

---

**Version:** 1.0.0  
**Last Updated:** December 19, 2024
