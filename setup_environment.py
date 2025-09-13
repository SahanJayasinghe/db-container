#!/usr/bin/env python3
"""
Environment Setup Script
Creates secure .env file and validates configuration
"""

import os
import secrets
import string
from pathlib import Path

def generate_secure_password(length: int = 16) -> str:
    """Generate a secure random password"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def create_env_file():
    """Create .env file with secure credentials"""
    env_file = Path(".env")
    
    if env_file.exists():
        print("⚠️  .env file already exists. Backing up to .env.backup")
        env_file.rename(".env.backup")
    
    # Generate secure passwords
    root_password = generate_secure_password(20)
    app_password = generate_secure_password(20)
    
    env_content = f"""# Database Configuration
MYSQL_ROOT_PASSWORD={root_password}
MYSQL_DATABASE=publishing_db
MYSQL_USER=app_user
MYSQL_PASSWORD={app_password}

# Application Configuration
DB_HOST=mysql
DB_PORT=3306
DB_NAME=publishing_db
DB_USER=app_user
DB_PASSWORD={app_password}
"""
    
    with open(env_file, 'w') as f:
        f.write(env_content)
    
    print("✅ Created secure .env file with generated passwords")
    print(f"📝 Root password: {root_password}")
    print(f"📝 App password: {app_password}")
    print("⚠️  Save these passwords securely!")
    
    return True

def validate_environment():
    """Validate environment configuration"""
    print("\n=== Environment Validation ===")
    
    # Check if .env exists
    if not Path(".env").exists():
        print("❌ .env file not found")
        return False
    
    # Check required environment variables
    required_vars = [
        'MYSQL_ROOT_PASSWORD',
        'MYSQL_DATABASE', 
        'MYSQL_USER',
        'MYSQL_PASSWORD',
        'DB_HOST',
        'DB_PORT',
        'DB_NAME',
        'DB_USER',
        'DB_PASSWORD'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {missing_vars}")
        return False
    
    print("✅ All required environment variables are set")
    return True

def main():
    """Main setup function"""
    print("🔐 Setting up secure environment...")
    
    # Create .env file
    if create_env_file():
        print("\n✅ Environment setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Save the generated passwords securely")
    print("2. Restart Docker containers: docker-compose down && docker-compose up -d")
    print("3. Test the secure connection: python utils/db_connection.py")
    print("\n📝 Note: Use .env.example as a template for other environments")
    else:
        print("❌ Environment setup failed")

if __name__ == "__main__":
    main()
