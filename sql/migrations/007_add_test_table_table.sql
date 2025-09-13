-- Migration: Add test_table table
-- Generated: 2025-09-13 08:15:14

USE publishing_db;

CREATE TABLE IF NOT EXISTS test_table (
    id INT,
    name VARCHAR(100),
    description TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Record migration
INSERT INTO schema_migrations (version, description) 
VALUES ('007_add_test_table_table', 'Add test_table table')
ON DUPLICATE KEY UPDATE 
    description = VALUES(description),
    applied_at = CURRENT_TIMESTAMP;
