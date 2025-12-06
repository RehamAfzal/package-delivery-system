#!/usr/bin/env python3
"""
Script to create a 2025 test package
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta

DB_CONFIG = {
    'host': 'localhost',
    'database': 'package_delivery',
    'user': 'app_user',
    'password': 'app_password_2025'
}

def create_2025_package():
    """Create a 2025 test package"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)
        
        print("Connected to database successfully!")
        
        # Get first customer
        cursor.execute("SELECT customer_id, first_name, last_name FROM Customer LIMIT 1")
        customer = cursor.fetchone()
        customer_id = customer['customer_id']
        print(f"Using customer: {customer['first_name']} {customer['last_name']} (ID: {customer_id})")
        
        # Get first recipient
        cursor.execute("SELECT recipient_id, first_name, last_name FROM Recipient LIMIT 1")
        recipient = cursor.fetchone()
        recipient_id = recipient['recipient_id']
        print(f"Using recipient: {recipient['first_name']} {recipient['last_name']} (ID: {recipient_id})")
        
        # Get first service
        cursor.execute("SELECT service_id, service_name FROM ServiceType LIMIT 1")
        service = cursor.fetchone()
        service_id = service['service_id']
        print(f"Using service: {service['service_name']} (ID: {service_id})")
        
        # Get first package type
        cursor.execute("SELECT package_type_id, type_name FROM PackageType LIMIT 1")
        package_type = cursor.fetchone()
        package_type_id = package_type['package_type_id']
        print(f"Using package type: {package_type['type_name']} (ID: {package_type_id})")
        
        # Check if TRK-2025-001 already exists
        cursor.execute("SELECT tracking_number FROM Package WHERE tracking_number = 'TRK-2025-001'")
        if cursor.fetchone():
            print("\n[INFO] Package TRK-2025-001 already exists!")
            cursor.execute("SELECT tracking_number, status FROM Package WHERE tracking_number = 'TRK-2025-001'")
            pkg = cursor.fetchone()
            print(f"Status: {pkg['status']}")
        else:
            print("\nCreating package TRK-2025-001...")
            
            created_date = datetime.now() - timedelta(days=2)
            promised_date = created_date + timedelta(days=3)
            status = 'IN_TRANSIT'
            
            cursor.execute("""
                INSERT INTO Package (tracking_number, customer_id, recipient_id, service_id,
                                   package_type_id, weight_kg, declared_value, contents_description,
                                   is_hazardous, is_international, created_date, promised_delivery_date, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                'TRK-2025-001',
                customer_id,
                recipient_id,
                service_id,
                package_type_id,
                2.5,  # weight
                75.00,  # declared value
                'Sample package contents for testing',
                False,
                False,
                created_date,
                promised_date,
                status
            ))
            
            package_id = cursor.lastrowid
            
            # Create tracking history
            cursor.execute("""
                INSERT INTO PackageTracking (package_id, location_type, warehouse_id, status, timestamp, notes)
                VALUES (%s, 'WAREHOUSE', 1, 'PENDING', %s, 'Package received at warehouse')
            """, (package_id, created_date))
            
            cursor.execute("""
                INSERT INTO PackageTracking (package_id, location_type, truck_id, status, timestamp, notes)
                VALUES (%s, 'TRUCK', 1, 'IN_TRANSIT', %s, 'Package loaded onto truck and out for delivery')
            """, (package_id, created_date + timedelta(days=1)))
            
            conn.commit()
            print(f"[OK] Successfully created package TRK-2025-001 (Status: {status})")
            print(f"Package ID: {package_id}")
        
        # Show all 2025 packages
        cursor.execute("SELECT tracking_number, status, created_date FROM Package WHERE tracking_number LIKE 'TRK-2025-%' ORDER BY created_date DESC")
        packages = cursor.fetchall()
        print(f"\nAll 2025 packages ({len(packages)}):")
        for pkg in packages:
            print(f"  - {pkg['tracking_number']} (Status: {pkg['status']}, Created: {pkg['created_date']})")
        
    except Error as e:
        print(f"Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("\nDatabase connection closed.")

if __name__ == '__main__':
    create_2025_package()

