#!/usr/bin/env python3
"""
Package Delivery Company - Command Line Interface
CSC 411/511 Course Project
CLI for database operations
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'database': 'package_delivery',
    'user': 'app_user',
    'password': 'app_password_2025'
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def track_package(tracking_number):
    """Track a package by tracking number"""
    conn = get_db_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT p.*, c.first_name AS customer_first, c.last_name AS customer_last,
                   r.first_name AS recipient_first, r.last_name AS recipient_last,
                   st.service_name, pt.type_name
            FROM Package p
            JOIN Customer c ON p.customer_id = c.customer_id
            JOIN Recipient r ON p.recipient_id = r.recipient_id
            JOIN ServiceType st ON p.service_id = st.service_id
            JOIN PackageType pt ON p.package_type_id = pt.package_type_id
            WHERE p.tracking_number = %s
        """
        cursor.execute(query, (tracking_number,))
        package = cursor.fetchone()
        
        if not package:
            print(f"Package {tracking_number} not found.")
            return
        
        print("\n" + "="*60)
        print("PACKAGE TRACKING INFORMATION")
        print("="*60)
        print(f"Tracking Number: {package['tracking_number']}")
        print(f"Status: {package['status']}")
        print(f"Customer: {package['customer_first']} {package['customer_last']}")
        print(f"Recipient: {package['recipient_first']} {package['recipient_last']}")
        print(f"Service: {package['service_name']}")
        print(f"Package Type: {package['type_name']}")
        print(f"Weight: {package['weight_kg']} kg")
        print(f"Created: {package['created_date']}")
        print(f"Promised Delivery: {package['promised_delivery_date']}")
        if package['actual_delivery_date']:
            print(f"Actual Delivery: {package['actual_delivery_date']}")
        print("="*60)
        
        # Get tracking history
        tracking_query = """
            SELECT pt.*, t.truck_number, w.name AS warehouse_name
            FROM PackageTracking pt
            LEFT JOIN Truck t ON pt.truck_id = t.truck_id
            LEFT JOIN Warehouse w ON pt.warehouse_id = w.warehouse_id
            WHERE pt.package_id = %s
            ORDER BY pt.timestamp ASC
        """
        cursor.execute(tracking_query, (package['package_id'],))
        history = cursor.fetchall()
        
        if history:
            print("\nTRACKING HISTORY:")
            print("-"*60)
            for record in history:
                location = ""
                if record['truck_number']:
                    location = f"Truck {record['truck_number']}"
                elif record['warehouse_name']:
                    location = record['warehouse_name']
                else:
                    location = "In Transit"
                
                print(f"{record['timestamp']} - {record['status']} - {location}")
                if record['notes']:
                    print(f"  Note: {record['notes']}")
    
    except Error as e:
        print(f"Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def show_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("PACKAGE DELIVERY COMPANY - CLI")
    print("="*60)
    print("1. Track Package")
    print("2. View Customer Bills")
    print("3. Top Customers (Packages)")
    print("4. Top Customers (Spending)")
    print("5. Late Deliveries")
    print("6. Exit")
    print("="*60)

def main():
    """Main CLI loop"""
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            tracking_number = input("Enter tracking number: ").strip()
            track_package(tracking_number)
        
        elif choice == '2':
            customer_id = input("Enter customer ID: ").strip()
            # Implement billing view
            print("Billing feature - to be implemented")
        
        elif choice == '3':
            # Implement top customers query
            print("Top customers query - to be implemented")
        
        elif choice == '4':
            # Implement top spenders query
            print("Top spenders query - to be implemented")
        
        elif choice == '5':
            # Implement late deliveries query
            print("Late deliveries query - to be implemented")
        
        elif choice == '6':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == '__main__':
    main()




