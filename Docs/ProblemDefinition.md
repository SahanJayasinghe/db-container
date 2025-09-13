# Containerized Database with Seeding and Migration

## The Problem
We’re modernizing our development workflows by containerizing services, including databases.

## Task
Build a minimal database container setup using Docker Compose, modeling a simplified publishing domain.

## Requirements
* Use any SQL-based database you prefer
* Define three entities:
    - Author: ID, name, country
    - Book: ID, title, publication year, author_id (Foreign Key)
    - Publisher: ID, name, city
* Set up:
    - An initial schema
    - A seed process that populates sample data
    - A schema migration that adds a new table (e.g., a Genre table or adds a column to an existing one)
* Run the entire environment using docker-compose

## Considerations
* How do you ensure the seed and migration steps are predictable and repeatable?
* What process would you put in place to validate schema upgrades?
