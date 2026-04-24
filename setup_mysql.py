#!/usr/bin/env python3
"""
MySQL Clever Cloud Setup Script
This script helps you configure your MySQL password and test the connection.
"""

import mysql.connector
import os
from getpass import getpass

def test_mysql_connection(host, user, password, database, port=3306):
    """Test MySQL connection to Clever Cloud."""
    try:
        print("🔍 Testing MySQL connection to Clever Cloud...")
        
        config = {
            'host': host,
            'user': user,
            'password': password,
            'database': database,
            'port': port,
            'autocommit': True,
            'buffered': True
        }
        
        # Test connection
        connection = mysql.connector.connect(**config)
        cursor = connection.cursor()
        
        # Test query
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]
        
        print(f"✅ Connected successfully!")
        print(f"📊 MySQL Version: {version}")
        print(f"🏠 Host: {host}")
        print(f"👤 User: {user}")
        print(f"📚 Database: {database}")
        
        # Check if tables exist
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"📋 Tables found: {len(tables)}")
        
        if tables:
            print("   Existing tables:")
            for table in tables:
                print(f"   - {table[0]}")
        else:
            print("   No tables found - will be created on first app run")
        
        cursor.close()
        connection.close()
        
        return True
        
    except mysql.connector.Error as err:
        print(f"❌ Connection failed: {err}")
        return False

def update_app_password(password):
    """Update the password in app.py file."""
    try:
        with open('app.py', 'r') as f:
            content = f.read()
        
        # Replace the placeholder password
        old_line = "    'password': 'your_password_here',  # Replace with actual password"
        new_line = f"    'password': '{password}',  # Clever Cloud MySQL password"
        
        if old_line in content:
            content = content.replace(old_line, new_line)
            
            with open('app.py', 'w') as f:
                f.write(content)
            
            print("✅ Password updated in app.py")
            return True
        else:
            print("⚠️  Password placeholder not found in app.py")
            return False
            
    except Exception as e:
        print(f"❌ Error updating app.py: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 MySQL Clever Cloud Setup")
    print("=" * 50)
    
    # Clever Cloud MySQL Configuration
    host = 'bpgvazf65ciwy0ujyqle-mysql.services.clever-cloud.com'
    user = 'uakamy2ijuhbcbmi'
    database = 'bpgvazf65ciwy0ujyqle'
    port = 3306
    
    print(f"📍 Host: {host}")
    print(f"👤 User: {user}")
    print(f"📚 Database: {database}")
    print(f"🔌 Port: {port}")
    print()
    
    # Get password
    print("🔐 Please enter your MySQL password:")
    password = getpass("Password: ")
    
    if not password:
        print("❌ Password cannot be empty")
        return
    
    print()
    
    # Test connection
    if test_mysql_connection(host, user, password, database, port):
        print()
        print("🔧 Updating app.py with your password...")
        
        if update_app_password(password):
            print()
            print("🎉 Setup completed successfully!")
            print()
            print("Next steps:")
            print("1. Install requirements: pip install -r requirements.txt")
            print("2. Run the app: python app.py")
            print("3. The app will automatically create the MySQL tables")
            print()
        else:
            print("⚠️  Connection successful but couldn't update app.py")
            print("Please manually update the password in app.py")
    else:
        print()
        print("❌ Setup failed. Please check your credentials and try again")

if __name__ == "__main__":
    main()
