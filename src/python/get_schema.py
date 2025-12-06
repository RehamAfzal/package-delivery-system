#!/usr/bin/env python3
"""Get database schema for E-R diagram"""

import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'database': 'package_delivery',
    'user': 'app_user',
    'password': 'app_password_2025'
}

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

# Get all tables
cursor.execute("SHOW TABLES")
tables = [row[0] for row in cursor.fetchall()]

print("=" * 80)
print("DATABASE SCHEMA FOR E-R DIAGRAM")
print("=" * 80)
print()

for table in tables:
    print(f"TABLE: {table.upper()}")
    print("-" * 80)
    
    # Get columns
    cursor.execute(f"DESCRIBE {table}")
    columns = cursor.fetchall()
    
    primary_keys = []
    foreign_keys = []
    
    for col in columns:
        col_name, col_type, nullable, key, default, extra = col
        print(f"  {col_name}: {col_type} {'(PK)' if key == 'PRI' else '(FK)' if key == 'MUL' else ''}")
        if key == 'PRI':
            primary_keys.append(col_name)
        if 'id' in col_name.lower() and col_name != f"{table}_id" and key == 'MUL':
            foreign_keys.append(col_name)
    
    if primary_keys:
        print(f"\n  Primary Key: {', '.join(primary_keys)}")
    if foreign_keys:
        print(f"  Foreign Keys: {', '.join(foreign_keys)}")
    
    print()
    print()

cursor.close()
conn.close()

