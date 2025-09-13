# Database Schema Documentation

## Overview

The publishing database models a simplified publishing domain with three core entities: Authors, Books, and Publishers. The schema includes proper relationships, constraints, and additional tables for extended functionality.

## Core Tables

### Authors Table
**Purpose:** Stores information about book authors

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique author identifier |
| name | VARCHAR(255) | NOT NULL | Author's full name |
| country | VARCHAR(100) | NOT NULL | Author's country of origin |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Record update timestamp |

**Indexes:**
- PRIMARY KEY (id)
- INDEX idx_author_name (name)
- INDEX idx_author_country (country)

### Publishers Table
**Purpose:** Stores information about publishing companies

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique publisher identifier |
| name | VARCHAR(255) | NOT NULL | Publisher company name |
| city | VARCHAR(100) | NOT NULL | Publisher's city location |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Record update timestamp |

**Indexes:**
- PRIMARY KEY (id)
- INDEX idx_publisher_name (name)
- INDEX idx_publisher_city (city)

### Books Table
**Purpose:** Stores information about published books

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique book identifier |
| title | VARCHAR(500) | NOT NULL | Book title |
| publication_year | INT | CHECK (publication_year >= 1000 AND publication_year <= 2030) | Year of publication |
| author_id | INT | NOT NULL, FOREIGN KEY | Reference to authors.id |
| publisher_id | INT | FOREIGN KEY | Reference to publishers.id |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Record update timestamp |

**Indexes:**
- PRIMARY KEY (id)
- INDEX idx_book_title (title)
- INDEX idx_book_year (publication_year)
- INDEX idx_book_author (author_id)
- INDEX idx_book_publisher (publisher_id)

**Foreign Keys:**
- `books.author_id` → `authors.id` (ON DELETE CASCADE, ON UPDATE CASCADE)
- `books.publisher_id` → `publishers.id` (ON DELETE SET NULL, ON UPDATE CASCADE)

## Migration Tables

### Genre Table
**Purpose:** Stores book genre information

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique genre identifier |
| name | VARCHAR(100) | NOT NULL, UNIQUE | Genre name |
| description | TEXT | | Genre description |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Record update timestamp |

**Indexes:**
- PRIMARY KEY (id)
- UNIQUE KEY uk_genre_name (name)

### Book_Genres Table (Junction Table)
**Purpose:** Implements many-to-many relationship between books and genres

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| book_id | INT | NOT NULL, FOREIGN KEY | Reference to books.id |
| genre_id | INT | NOT NULL, FOREIGN KEY | Reference to genre.id |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation timestamp |

**Indexes:**
- PRIMARY KEY (book_id, genre_id)

**Foreign Keys:**
- `book_genres.book_id` → `books.id` (ON DELETE CASCADE, ON UPDATE CASCADE)
- `book_genres.genre_id` → `genre.id` (ON DELETE CASCADE, ON UPDATE CASCADE)

## System Tables

### Schema_Migrations Table
**Purpose:** Tracks applied database migrations

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| version | VARCHAR(255) | PRIMARY KEY | Migration version identifier |
| description | TEXT | | Migration description |
| applied_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | When migration was applied |

## Relationships

### One-to-Many Relationships
- **Author → Books**: One author can write many books
- **Publisher → Books**: One publisher can publish many books

### Many-to-Many Relationships
- **Books ↔ Genres**: Books can have multiple genres, genres can apply to multiple books

## Constraints and Business Rules

### Data Integrity Constraints
1. **Publication Year**: Must be between 1000 and 2030
2. **Author Reference**: Every book must have a valid author
3. **Publisher Reference**: Books can have null publisher (optional)
4. **Genre Uniqueness**: Genre names must be unique
5. **Book-Genre Uniqueness**: Each book-genre combination can only exist once

### Referential Integrity
- Deleting an author cascades to delete all their books
- Deleting a publisher sets book publisher_id to NULL
- Deleting a book removes all its genre associations
- Deleting a genre removes all book associations

## Sample Data

### Authors (10 records)
- International authors from different countries
- Includes well-known literary figures
- Covers various time periods

### Publishers (8 records)
- Major publishing houses from different cities
- Mix of commercial and academic publishers
- Global distribution

### Books (32 records)
- Diverse collection of literary works
- Proper author-publisher relationships
- Covers various publication years
- Includes classic and contemporary works

### Genres (8 records)
- Common literary genres
- Clear descriptions for each genre
- Many-to-many relationships with books

## Performance Considerations

### Indexing Strategy
- Primary keys on all tables
- Foreign key indexes for join performance
- Search indexes on commonly queried fields
- Composite indexes for junction tables

### Query Optimization
- Foreign key constraints enable efficient joins
- Proper indexing supports common query patterns
- Normalized structure reduces data redundancy

## Migration History

### Initial Schema (001_create_schema.sql)
- Created core tables: authors, books, publishers
- Established foreign key relationships
- Added constraints and indexes

### Genre Extension (003_add_genre_table.sql)
- Added genre table for categorization
- Implemented many-to-many relationship
- Created junction table with proper constraints

## Security Considerations

### Data Protection
- No sensitive personal information stored
- All data is sample/demonstration data
- Proper access controls via database users

### SQL Injection Prevention
- Parameterized queries in application code
- Input validation in CLI tools
- Secure connection handling

## Backup and Recovery

### Data Backup
- Regular database dumps recommended
- Migration files provide schema versioning
- Seed files enable data recreation

### Recovery Procedures
- Use migration system for schema recovery
- Reapply seed data for sample data restoration
- Full reset capability available via CLI

---

For technical implementation details, see [CLI_Commands.md](CLI_Commands.md) and [README.md](../README.md).
