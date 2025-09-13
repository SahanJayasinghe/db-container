-- Sample Data for Publishing Database
-- Generated: 2025-09-13
-- Description: Realistic sample data for authors, publishers, and books

-- Clear existing data (in case of reseeding)
DELETE FROM books;
DELETE FROM authors;
DELETE FROM publishers;

-- Reset auto-increment counters
ALTER TABLE authors AUTO_INCREMENT = 1;
ALTER TABLE publishers AUTO_INCREMENT = 1;
ALTER TABLE books AUTO_INCREMENT = 1;

-- Insert Sample Authors (10 authors from different countries)
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('J.K. Rowling', 'United Kingdom', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('George R.R. Martin', 'United States', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Haruki Murakami', 'Japan', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Gabriel García Márquez', 'Colombia', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Chimamanda Ngozi Adichie', 'Nigeria', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Isabel Allende', 'Chile', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Salman Rushdie', 'India', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Margaret Atwood', 'Canada', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Umberto Eco', 'Italy', NOW(), NOW());
INSERT INTO authors (name, country, created_at, updated_at) VALUES ('Milan Kundera', 'Czech Republic', NOW(), NOW());

-- Insert Sample Publishers (8 publishers from different cities)
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Penguin Random House', 'New York', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('HarperCollins', 'New York', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Simon & Schuster', 'New York', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Macmillan Publishers', 'London', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Hachette Livre', 'Paris', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Scholastic Corporation', 'New York', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Oxford University Press', 'Oxford', NOW(), NOW());
INSERT INTO publishers (name, city, created_at, updated_at) VALUES ('Faber and Faber', 'London', NOW(), NOW());

-- Insert Sample Books (32 books with proper relationships)
-- J.K. Rowling books (author_id = 1, publisher_id = 4)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Philosopher\'s Stone', 1997, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Chamber of Secrets', 1998, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Prisoner of Azkaban', 1999, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Goblet of Fire', 2000, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Order of the Phoenix', 2003, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Half-Blood Prince', 2005, 1, 4, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Harry Potter and the Deathly Hallows', 2007, 1, 4, NOW(), NOW());

-- George R.R. Martin books (author_id = 2, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('A Game of Thrones', 1996, 2, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('A Clash of Kings', 1998, 2, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('A Storm of Swords', 2000, 2, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('A Feast for Crows', 2005, 2, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('A Dance with Dragons', 2011, 2, 1, NOW(), NOW());

-- Haruki Murakami books (author_id = 3, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Norwegian Wood', 1987, 3, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Kafka on the Shore', 2002, 3, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('1Q84', 2009, 3, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Wind-Up Bird Chronicle', 1994, 3, 1, NOW(), NOW());

-- Gabriel García Márquez books (author_id = 4, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('One Hundred Years of Solitude', 1967, 4, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Love in the Time of Cholera', 1985, 4, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Chronicle of a Death Foretold', 1981, 4, 1, NOW(), NOW());

-- Chimamanda Ngozi Adichie books (author_id = 5, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Half of a Yellow Sun', 2006, 5, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Americanah', 2013, 5, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Purple Hibiscus', 2003, 5, 1, NOW(), NOW());

-- Isabel Allende books (author_id = 6, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The House of the Spirits', 1982, 6, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Eva Luna', 1987, 6, 1, NOW(), NOW());

-- Salman Rushdie books (author_id = 7, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Midnight\'s Children', 1981, 7, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Satanic Verses', 1988, 7, 1, NOW(), NOW());

-- Margaret Atwood books (author_id = 8, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Handmaid\'s Tale', 1985, 8, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Blind Assassin', 2000, 8, 1, NOW(), NOW());

-- Umberto Eco books (author_id = 9, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Name of the Rose', 1980, 9, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('Foucault\'s Pendulum', 1988, 9, 1, NOW(), NOW());

-- Milan Kundera books (author_id = 10, publisher_id = 1)
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Unbearable Lightness of Being', 1984, 10, 1, NOW(), NOW());
INSERT INTO books (title, publication_year, author_id, publisher_id, created_at, updated_at) VALUES ('The Book of Laughter and Forgetting', 1979, 10, 1, NOW(), NOW());