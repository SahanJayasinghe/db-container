-- Migration: Add genre table
-- Generated: 2025-09-13 07:30:44

USE publishing_db;

CREATE TABLE IF NOT EXISTS genre (
    id INT,
    name VARCHAR(100),
    description TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Record migration
INSERT INTO schema_migrations (version, description) 
VALUES ('002_add_genre_table', 'Add genre table')
ON DUPLICATE KEY UPDATE 
    description = VALUES(description),
    applied_at = CURRENT_TIMESTAMP;
