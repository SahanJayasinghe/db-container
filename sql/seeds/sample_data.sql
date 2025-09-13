-- Sample Data for Publishing Database
-- Generated: 2025-09-13
-- Description: Realistic sample data for authors, publishers, and books

USE publishing_db;

-- Clear existing data (in case of reseeding)
DELETE FROM books;
DELETE FROM authors;
DELETE FROM publishers;

-- Reset auto-increment counters
ALTER TABLE authors AUTO_INCREMENT = 1;
ALTER TABLE publishers AUTO_INCREMENT = 1;
ALTER TABLE books AUTO_INCREMENT = 1;

-- Insert Sample Authors (10 authors from different countries)
INSERT INTO authors (name, country, created_at, updated_at) VALUES
('J.K. Rowling', 'United Kingdom', NOW(), NOW()),
('George R.R. Martin', 'United States', NOW(), NOW()),
('Haruki Murakami', 'Japan', NOW(), NOW()),
('Gabriel García Márquez', 'Colombia', NOW(), NOW()),
('Chimamanda Ngozi Adichie', 'Nigeria', NOW(), NOW()),
('Isabel Allende', 'Chile', NOW(), NOW()),
('Salman Rushdie', 'India', NOW(), NOW()),
('Margaret Atwood', 'Canada', NOW(), NOW()),
('Umberto Eco', 'Italy', NOW(), NOW()),
('Milan Kundera', 'Czech Republic', NOW(), NOW());

-- Insert Sample Publishers (8 publishers from different cities)
INSERT INTO publishers (name, city, created_at, updated_at) VALUES
('Penguin Random House', 'New York', NOW(), NOW()),
('HarperCollins', 'New York', NOW(), NOW()),
('Simon & Schuster', 'New York', NOW(), NOW()),
('Macmillan Publishers', 'London', NOW(), NOW()),
('Hachette Livre', 'Paris', NOW(), NOW()),
('Scholastic Corporation', 'New York', NOW(), NOW()),
('Oxford University Press', 'Oxford', NOW(), NOW()),
('Faber and Faber', 'London', NOW(), NOW());

-- Insert Sample Books (25 books with proper relationships)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES
-- J.K. Rowling books
('Harry Potter and the Philosopher\'s Stone', 1997, 1, 4, NOW(), NOW()),
('Harry Potter and the Chamber of Secrets', 1998, 1, 4, NOW(), NOW()),
('Harry Potter and the Prisoner of Azkaban', 1999, 1, 4, NOW(), NOW()),
('Harry Potter and the Goblet of Fire', 2000, 1, 4, NOW(), NOW()),
('Harry Potter and the Order of the Phoenix', 2003, 1, 4, NOW(), NOW()),
('Harry Potter and the Half-Blood Prince', 2005, 1, 4, NOW(), NOW()),
('Harry Potter and the Deathly Hallows', 2007, 1, 4, NOW(), NOW()),

-- George R.R. Martin books
('A Game of Thrones', 1996, 2, 1, NOW(), NOW()),
('A Clash of Kings', 1998, 2, 1, NOW(), NOW()),
('A Storm of Swords', 2000, 2, 1, NOW(), NOW()),
('A Feast for Crows', 2005, 2, 1, NOW(), NOW()),
('A Dance with Dragons', 2011, 2, 1, NOW(), NOW()),

-- Haruki Murakami books
('Norwegian Wood', 1987, 3, 1, NOW(), NOW()),
('Kafka on the Shore', 2002, 3, 1, NOW(), NOW()),
('1Q84', 2009, 3, 1, NOW(), NOW()),
('The Wind-Up Bird Chronicle', 1994, 3, 1, NOW(), NOW()),

-- Gabriel García Márquez books
('One Hundred Years of Solitude', 1967, 4, 1, NOW(), NOW()),
('Love in the Time of Cholera', 1985, 4, 1, NOW(), NOW()),
('Chronicle of a Death Foretold', 1981, 4, 1, NOW(), NOW()),

-- Chimamanda Ngozi Adichie books
('Half of a Yellow Sun', 2006, 5, 1, NOW(), NOW()),
('Americanah', 2013, 5, 1, NOW(), NOW()),
('Purple Hibiscus', 2003, 5, 1, NOW(), NOW()),

-- Isabel Allende books
('The House of the Spirits', 1982, 6, 1, NOW(), NOW()),
('Eva Luna', 1987, 6, 1, NOW(), NOW()),

-- Salman Rushdie books
('Midnight\'s Children', 1981, 7, 1, NOW(), NOW()),
('The Satanic Verses', 1988, 7, 1, NOW(), NOW()),

-- Margaret Atwood books
('The Handmaid\'s Tale', 1985, 8, 1, NOW(), NOW()),
('The Blind Assassin', 2000, 8, 1, NOW(), NOW()),

-- Umberto Eco books
('The Name of the Rose', 1980, 9, 1, NOW(), NOW()),
('Foucault\'s Pendulum', 1988, 9, 1, NOW(), NOW()),

-- Milan Kundera books
('The Unbearable Lightness of Being', 1984, 10, 1, NOW(), NOW()),
('The Book of Laughter and Forgetting', 1979, 10, 1, NOW(), NOW());

-- Verify data integrity
SELECT 
    'Authors' as table_name, 
    COUNT(*) as record_count 
FROM authors
UNION ALL
SELECT 
    'Publishers' as table_name, 
    COUNT(*) as record_count 
FROM publishers
UNION ALL
SELECT 
    'Books' as table_name, 
    COUNT(*) as record_count 
FROM books;

-- Show sample relationships
SELECT 
    b.title,
    b.publication_year,
    a.name as author_name,
    a.country as author_country,
    p.name as publisher_name,
    p.city as publisher_city
FROM books b
JOIN authors a ON b.author_id = a.id
JOIN publishers p ON b.publisher_id = p.id
ORDER BY b.publication_year DESC
LIMIT 10;
