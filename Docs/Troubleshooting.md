# Troubleshooting Guide

This guide helps diagnose and resolve common issues with the containerized database system.

## Quick Diagnostics

### Check System Status
```bash
# Check if Docker is running
docker --version
docker ps

# Check container status
docker-compose ps

# Check database connection
python db-migrate.py status
```

## Common Issues and Solutions

### 1. Docker Issues

#### Docker Desktop Not Running
**Symptoms:**
```
unable to get image 'mysql:8.0': error during connect: Get "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/v1.49/images/mysql:8.0/json": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file
```

**Solution:**
1. Start Docker Desktop
2. Wait for it to fully initialize
3. Verify with `docker ps`

#### Container Won't Start
**Symptoms:**
```
ERROR: for mysql  Cannot start service mysql: driver failed programming external connectivity
```

**Solution:**
```bash
# Check if port 3306 is already in use
netstat -an | findstr :3306

# Stop conflicting services or change port in docker-compose.yml
docker-compose down
docker-compose up -d
```

### 2. Database Connection Issues

#### Connection Refused
**Symptoms:**
```
❌ Database connection failed
```

**Diagnosis:**
```bash
# Check container logs
docker-compose logs mysql

# Check if container is healthy
docker-compose ps
```

**Solutions:**
1. **Container not running:**
   ```bash
   docker-compose up -d
   ```

2. **Wrong credentials:**
   - Check `.env` file exists and is correct
   - Regenerate with `python setup-environment.py`

3. **Network issues:**
   ```bash
   # Restart containers
   docker-compose restart
   ```

#### Authentication Failed
**Symptoms:**
```
Access denied for user 'app_user'@'172.18.0.1' (using password: YES)
```

**Solution:**
```bash
# Regenerate environment file
python setup-environment.py

# Restart containers
docker-compose down
docker-compose up -d
```

### 3. Migration Issues

#### Migration File Not Found
**Symptoms:**
```
❌ Migration file not found: sql/migrations/001_create_schema.sql
```

**Solution:**
1. Check file exists: `ls sql/migrations/`
2. Verify file naming convention: `XXX_description.sql`
3. Check file permissions

#### Migration Already Applied
**Symptoms:**
```
⚠️  Migration 001_create_schema.sql already applied
```

**Solution:**
- This is normal behavior
- Use `python db-migrate.py status` to check current state

#### Foreign Key Constraint Errors
**Symptoms:**
```
✗ Query execution error: 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
```

**Solution:**
1. **During seeding:**
   ```bash
   # Reset and reseed
   python db-migrate.py reset --reseed
   ```

2. **During migration:**
   - Check migration file order
   - Ensure parent tables exist before child tables

### 4. Data Issues

#### No Data After Seeding
**Symptoms:**
```
Authors: 0, Publishers: 0, Books: 0
```

**Diagnosis:**
```bash
# Check if seed file executed
python db-migrate.py validate

# Check seed file exists
ls sql/seeds/
```

**Solution:**
```bash
# Force reseed
python db-migrate.py seed --force
```

#### Orphaned Records
**Symptoms:**
```
❌ Found X books with invalid author_id
```

**Solution:**
```bash
# Reset and reseed
python db-migrate.py reset --reseed
```

### 5. CLI Tool Issues

#### Command Not Found
**Symptoms:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Install Python 3.9+
2. Add Python to PATH
3. Use full path: `C:\Python39\python.exe db-migrate.py`

#### Permission Denied
**Symptoms:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
```bash
# Make scripts executable (Linux/Mac)
chmod +x db-migrate.py setup-environment.py secure-migrate.py

# Run as administrator (Windows)
```

#### Unicode Errors
**Symptoms:**
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Solution:**
- This is a Windows console issue
- Commands still work despite the error
- Use PowerShell or Windows Terminal for better Unicode support

### 6. Validation Issues

#### Schema Validation Failed
**Symptoms:**
```
❌ Schema validation FAILED - Issues found!
```

**Diagnosis:**
```bash
# Run detailed validation
python db-migrate.py validate
```

**Common Causes:**
1. Missing tables
2. Orphaned records
3. Constraint violations

**Solution:**
```bash
# Reset and rebuild
python db-migrate.py reset --reseed
python db-migrate.py validate
```

## Advanced Troubleshooting

### Complete Reset
```bash
# Stop and remove everything
docker-compose down -v

# Remove any orphaned containers
docker system prune -f

# Start fresh
docker-compose up -d
python db-migrate.py init
python db-migrate.py migrate
python db-migrate.py seed
```

### Database Inspection
```bash
# Connect to MySQL directly
docker exec -it publishing_db mysql -u app_user -p publishing_db

# Check tables
SHOW TABLES;

# Check data
SELECT COUNT(*) FROM authors;
SELECT COUNT(*) FROM books;
SELECT COUNT(*) FROM publishers;

# Check migrations
SELECT * FROM schema_migrations;
```

### Log Analysis
```bash
# Container logs
docker-compose logs mysql

# Application logs (if any)
python db-migrate.py migrate --verbose
```

### Performance Issues
```bash
# Check container resources
docker stats

# Check database performance
docker exec -it publishing_db mysql -u app_user -p publishing_db -e "SHOW PROCESSLIST;"
```

## Environment-Specific Issues

### Windows
- **Docker Desktop**: Ensure it's running and not in WSL2 mode if having issues
- **Path Issues**: Use full paths or add Python to PATH
- **Unicode**: Use PowerShell or Windows Terminal

### macOS
- **Docker Desktop**: Ensure it's running and has sufficient resources
- **Permissions**: May need to run with `sudo` for some operations

### Linux
- **Docker**: Ensure user is in docker group
- **Permissions**: Check file permissions on scripts
- **Dependencies**: Install required packages

## Getting Help

### Debug Information
When reporting issues, include:
```bash
# System information
docker --version
python --version
docker-compose --version

# Container status
docker-compose ps

# Migration status
python db-migrate.py status

# Validation results
python db-migrate.py validate
```

### Log Files
- Docker logs: `docker-compose logs`
- Application output: Console output from CLI commands
- Database logs: `docker-compose logs mysql`

## Prevention

### Best Practices
1. **Always validate after changes:**
   ```bash
   python db-migrate.py validate
   ```

2. **Use version control:**
   ```bash
   git add .
   git commit -m "Description of changes"
   ```

3. **Test on clean environment:**
   ```bash
   docker-compose down -v
   docker-compose up -d
   # Test your workflow
   ```

4. **Backup before major changes:**
   ```bash
   # Export database
   docker exec publishing_db mysqldump -u app_user -p publishing_db > backup.sql
   ```

### Monitoring
- Check container health regularly
- Monitor disk space for Docker volumes
- Validate schema after each migration
- Test seeding process periodically

---

For more information, see [README.md](../README.md) and [CLI_Commands.md](CLI_Commands.md).
