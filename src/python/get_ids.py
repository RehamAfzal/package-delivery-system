#!/usr/bin/env python3
"""Quick script to get available IDs for creating shipments"""

import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'database': 'package_delivery',
    'user': 'app_user',
    'password': 'app_password_2025'
}

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor(dictionary=True)

print("=== Available IDs for Creating Shipments ===\n")

# Customers
cursor.execute("SELECT customer_id, first_name, last_name, customer_type FROM Customer LIMIT 5")
print("CUSTOMERS:")
for row in cursor.fetchall():
    print(f"  ID: {row['customer_id']} - {row['first_name']} {row['last_name']} ({row['customer_type']})")

# Recipients
cursor.execute("SELECT recipient_id, first_name, last_name FROM Recipient LIMIT 5")
print("\nRECIPIENTS:")
for row in cursor.fetchall():
    print(f"  ID: {row['recipient_id']} - {row['first_name']} {row['last_name']}")

# Service Types
cursor.execute("SELECT service_id, service_name, delivery_days, base_price, price_per_kg FROM ServiceType")
print("\nSERVICE TYPES:")
for row in cursor.fetchall():
    print(f"  ID: {row['service_id']} - {row['service_name']} ({row['delivery_days']} days, ${row['base_price']} + ${row['price_per_kg']}/kg)")

# Package Types
cursor.execute("SELECT package_type_id, type_name FROM PackageType")
print("\nPACKAGE TYPES:")
for row in cursor.fetchall():
    print(f"  ID: {row['package_type_id']} - {row['type_name']}")

cursor.close()
conn.close()

