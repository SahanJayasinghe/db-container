-- Migration: Add invalid_table table
-- Generated: 2025-09-13 08:16:57

USE publishing_db;

CREATE TABLE IF NOT EXISTS invalid_table (
    id INVALID_TYPE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Record migration
INSERT INTO schema_migrations (version, description) 
VALUES ('009_add_invalid_table_table', 'Add invalid_table table')
ON DUPLICATE KEY UPDATE 
    description = VALUES(description),
    applied_at = CURRENT_TIMESTAMP;
