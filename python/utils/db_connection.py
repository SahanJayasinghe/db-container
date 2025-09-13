#!/usr/bin/env python3
"""
Secure Database Connection Utility
Handles database connections without exposing credentials in command line
"""

import os
import mysql.connector
from mysql.connector import Error
import yaml
from typing import Optional, Dict, Any

class SecureDBConnection:
    """Secure database connection handler"""
    
    def __init__(self, config_file: str = "config/database.yaml"):
        self.config_file = config_file
        self.connection = None
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load database configuration from YAML file with environment variable substitution"""
        try:
            with open(self.config_file, 'r') as file:
                content = file.read()
            
            # Replace environment variables
            content = os.path.expandvars(content)
            
            # Parse YAML
            config = yaml.safe_load(content)
            return config.get('database', {})
        except Exception as e:
            print(f"Error loading config: {e}")
            return {}
    
    def connect(self) -> bool:
        """Establish secure database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=self.config.get('host', 'localhost'),
                port=int(self.config.get('port', 3306)),
                database=self.config.get('name', 'publishing_db'),
                user=self.config.get('user', 'app_user'),
                password=self.config.get('password'),
                charset=self.config.get('charset', 'utf8mb4'),
                collation=self.config.get('collation', 'utf8mb4_unicode_ci'),
                autocommit=True
            )
            
            if self.connection.is_connected():
                print("✓ Database connection established successfully")
                return True
            else:
                print("✗ Failed to establish database connection")
                return False
                
        except Error as e:
            print(f"✗ Database connection error: {e}")
            return False
    
    def execute_query(self, query: str, params: tuple = None) -> Optional[list]:
        """Execute a query securely"""
        if not self.connection or not self.connection.is_connected():
            if not self.connect():
                return None
        
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params)
            
            if query.strip().upper().startswith(('SELECT', 'SHOW', 'DESCRIBE', 'EXPLAIN')):
                result = cursor.fetchall()
            else:
                result = cursor.rowcount
                # Consume any remaining results to avoid "Unread result found" error
                while cursor.nextset():
                    pass
            
            cursor.close()
            return result
            
        except Error as e:
            print(f"✗ Query execution error: {e}")
            return None
    
    def execute_file(self, file_path: str) -> bool:
        """Execute SQL file securely"""
        try:
            with open(file_path, 'r') as file:
                sql_content = file.read()
            
            # Split by semicolon and execute each statement
            statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
            
            for statement in statements:
                if statement and not statement.startswith('--'):
                    # Remove any trailing semicolons and whitespace
                    statement = statement.rstrip(';').strip()
                    if statement:
                        self.execute_query(statement)
            
            print(f"✓ Successfully executed {file_path}")
            return True
            
        except Exception as e:
            print(f"✗ Error executing file {file_path}: {e}")
            return False
    
    def close(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Database connection closed")
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()

def test_connection():
    """Test the secure database connection"""
    print("=== Testing Secure Database Connection ===")
    
    with SecureDBConnection() as db:
        if db.connection and db.connection.is_connected():
            # Test basic query
            result = db.execute_query("SELECT VERSION() as version")
            if result:
                print(f"✓ MySQL Version: {result[0]['version']}")
            
            # Test table listing
            result = db.execute_query("SHOW TABLES")
            if result:
                print(f"✓ Tables found: {[table['Tables_in_publishing_db'] for table in result]}")
            
            print("✓ Secure connection test successful")
            return True
        else:
            print("✗ Connection test failed")
            return False

if __name__ == "__main__":
    test_connection()
