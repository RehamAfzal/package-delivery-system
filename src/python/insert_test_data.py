#!/usr/bin/env python3
"""
Script to insert test data into the package_delivery database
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

def insert_test_data():
    """Insert test data into the database"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)
        
        print("Connected to database successfully!")
        
        # Check if we already have customers
        cursor.execute("SELECT COUNT(*) as count FROM Customer")
        customer_count = cursor.fetchone()['count']
        
        if customer_count == 0:
            print("Inserting test customers...")
            cursor.execute("""
                INSERT INTO Customer (first_name, last_name, email, phone, customer_type, address)
                VALUES 
                ('John', 'Doe', 'john.doe@email.com', '555-0101', 'INDIVIDUAL', '123 Main St, City, State 12345'),
                ('Jane', 'Smith', 'jane.smith@email.com', '555-0102', 'CONTRACT', '456 Oak Ave, City, State 12346'),
                ('Bob', 'Johnson', 'bob.johnson@email.com', '555-0103', 'INDIVIDUAL', '789 Pine Rd, City, State 12347')
            """)
            conn.commit()
            print("[OK] Test customers inserted")
        else:
            print(f"[OK] Found {customer_count} existing customers")
        
        # Get customer IDs
        cursor.execute("SELECT customer_id, first_name, last_name FROM Customer LIMIT 3")
        customers = cursor.fetchall()
        
        if len(customers) < 1:
            print("Error: Need at least 1 customer")
            return
        
        customer_id = customers[0]['customer_id']
        print(f"Using customer: {customers[0]['first_name']} {customers[0]['last_name']} (ID: {customer_id})")
        
        # Check if we have recipients
        cursor.execute("SELECT COUNT(*) as count FROM Recipient")
        recipient_count = cursor.fetchone()['count']
        
        if recipient_count == 0:
            print("Inserting test recipients...")
            cursor.execute("""
                INSERT INTO Recipient (first_name, last_name, address, phone)
                VALUES 
                ('Alice', 'Williams', '321 Elm St, City, State 12348', '555-0201'),
                ('Charlie', 'Brown', '654 Maple Dr, City, State 12349', '555-0202'),
                ('Diana', 'Prince', '987 Cedar Ln, City, State 12350', '555-0203')
            """)
            conn.commit()
            print("[OK] Test recipients inserted")
        else:
            print(f"[OK] Found {recipient_count} existing recipients")
        
        # Get recipient ID
        cursor.execute("SELECT recipient_id, first_name, last_name FROM Recipient LIMIT 1")
        recipient = cursor.fetchone()
        recipient_id = recipient['recipient_id']
        print(f"Using recipient: {recipient['first_name']} {recipient['last_name']} (ID: {recipient_id})")
        
        # Check service types
        cursor.execute("SELECT service_id, service_name FROM ServiceType")
        services = cursor.fetchall()
        if not services:
            print("Error: No service types found. Please run the database schema first.")
            return
        
        service_id = services[0]['service_id']
        print(f"Using service: {services[0]['service_name']} (ID: {service_id})")
        
        # Check package types
        cursor.execute("SELECT package_type_id, type_name FROM PackageType")
        package_types = cursor.fetchall()
        if not package_types:
            print("Error: No package types found. Please run the database schema first.")
            return
        
        package_type_id = package_types[0]['package_type_id']
        print(f"Using package type: {package_types[0]['type_name']} (ID: {package_type_id})")
        
        # Check if we already have packages
        cursor.execute("SELECT COUNT(*) as count FROM Package")
        package_count = cursor.fetchone()['count']
        
        if package_count == 0:
            print("Inserting test packages...")
            
            # Generate tracking numbers
            year = datetime.now().year
            tracking_numbers = [
                f"TRK-{year}-001",
                f"TRK-{year}-002",
                f"TRK-{year}-003"
            ]
            
            for i, tracking_number in enumerate(tracking_numbers):
                created_date = datetime.now() - timedelta(days=5-i)
                promised_date = created_date + timedelta(days=3)
                status = ['PENDING', 'IN_TRANSIT', 'DELIVERED'][i]
                actual_delivery = promised_date if status == 'DELIVERED' else None
                
                cursor.execute("""
                    INSERT INTO Package (tracking_number, customer_id, recipient_id, service_id,
                                       package_type_id, weight_kg, declared_value, contents_description,
                                       is_hazardous, is_international, created_date, promised_delivery_date,
                                       actual_delivery_date, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    tracking_number,
                    customer_id,
                    recipient_id,
                    service_id,
                    package_type_id,
                    2.5 + i * 0.5,  # weight
                    50.00 + i * 25,  # declared value
                    f'Test package {i+1} contents',
                    False,
                    False,
                    created_date,
                    promised_date,
                    actual_delivery_date,
                    status
                ))
                
                package_id = cursor.lastrowid
                
                # Create tracking history
                if status == 'PENDING':
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, warehouse_id, status, timestamp, notes)
                        VALUES (%s, 'WAREHOUSE', 1, 'PENDING', %s, 'Package received at warehouse')
                    """, (package_id, created_date))
                elif status == 'IN_TRANSIT':
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, warehouse_id, status, timestamp, notes)
                        VALUES (%s, 'WAREHOUSE', 1, 'PENDING', %s, 'Package received at warehouse')
                    """, (package_id, created_date))
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, truck_id, status, timestamp, notes)
                        VALUES (%s, 'TRUCK', 1, 'IN_TRANSIT', %s, 'Package loaded onto truck')
                    """, (package_id, created_date + timedelta(days=2)))
                elif status == 'DELIVERED':
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, warehouse_id, status, timestamp, notes)
                        VALUES (%s, 'WAREHOUSE', 1, 'PENDING', %s, 'Package received at warehouse')
                    """, (package_id, created_date))
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, truck_id, status, timestamp, notes)
                        VALUES (%s, 'TRUCK', 1, 'IN_TRANSIT', %s, 'Package loaded onto truck')
                    """, (package_id, created_date + timedelta(days=1)))
                    cursor.execute("""
                        INSERT INTO PackageTracking (package_id, location_type, status, timestamp, notes)
                        VALUES (%s, 'DELIVERY', 'DELIVERED', %s, 'Package delivered successfully')
                    """, (package_id, actual_delivery_date))
                
                print(f"  [OK] Created package {tracking_number} (Status: {status})")
            
            conn.commit()
            print(f"\n[OK] Successfully inserted {len(tracking_numbers)} test packages!")
            print(f"\nYou can now track these packages:")
            for tn in tracking_numbers:
                print(f"  - {tn}")
        else:
            print(f"[OK] Found {package_count} existing packages")
            # Show existing tracking numbers
            cursor.execute("SELECT tracking_number, status FROM Package ORDER BY created_date DESC LIMIT 5")
            packages = cursor.fetchall()
            print("\nExisting packages:")
            for pkg in packages:
                print(f"  - {pkg['tracking_number']} (Status: {pkg['status']})")
        
    except Error as e:
        print(f"Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("\nDatabase connection closed.")

if __name__ == '__main__':
    insert_test_data()

