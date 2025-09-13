-- Migration: Add book_genres table
-- Generated: 2025-09-13 08:02:45

USE publishing_db;

CREATE TABLE IF NOT EXISTS book_genres (
    book_id INT NOT NULL,
    genre_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (book_id, genre_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Add foreign key constraints after table creation
ALTER TABLE book_genres 
ADD CONSTRAINT fk_book_genres_book_id 
FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE ON UPDATE CASCADE;

ALTER TABLE book_genres 
ADD CONSTRAINT fk_book_genres_genre_id 
FOREIGN KEY (genre_id) REFERENCES genre(id) ON DELETE CASCADE ON UPDATE CASCADE;

-- Record migration
INSERT INTO schema_migrations (version, description) 
VALUES ('004_add_book_genres_table', 'Add book_genres table')
ON DUPLICATE KEY UPDATE 
    description = VALUES(description),
    applied_at = CURRENT_TIMESTAMP;
