#!/usr/bin/env python3
"""
Script to run all required queries and show results
Useful for testing queries and taking screenshots
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime

DB_CONFIG = {
    'host': 'localhost',
    'database': 'package_delivery',
    'user': 'app_user',
    'password': 'app_password_2025'
}

def print_separator(title):
    """Print a separator with title"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")

def query_1_truck_crash(truck_number='1721'):
    """Query 1: Truck crash scenario"""
    print_separator(f"QUERY 1: Truck {truck_number} Crash Scenario")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        # Find customers on truck
        query = """
            SELECT DISTINCT c.customer_id, c.first_name, c.last_name, c.email,
                   CONCAT(a.street_address, ', ', a.city, ', ', a.state, ' ', a.zip_code) AS address,
                   p.tracking_number, p.status
            FROM Customer c
            JOIN Package p ON c.customer_id = p.customer_id
            JOIN PackageTracking pt ON p.package_id = pt.package_id
            LEFT JOIN Address a ON c.customer_id = a.customer_id AND a.is_primary = 1
            WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = %s)
              AND pt.location_type = 'TRUCK'
              AND pt.status IN ('IN_TRANSIT', 'OUT_FOR_DELIVERY')
              AND pt.timestamp = (
                  SELECT MAX(pt2.timestamp)
                  FROM PackageTracking pt2
                  WHERE pt2.package_id = p.package_id
              )
        """
        cursor.execute(query, (truck_number,))
        customers = cursor.fetchall()
        
        print(f"Customers with packages on truck {truck_number}:")
        if customers:
            for c in customers:
                print(f"  - {c['first_name']} {c['last_name']} ({c['email']}) - Package: {c['tracking_number']}")
        else:
            print("  No customers found (truck may not exist or have no packages)")
        
        # Find recipients on truck
        query = """
            SELECT DISTINCT r.recipient_id, r.first_name, r.last_name,
                   CONCAT(a.street_address, ', ', a.city, ', ', a.state, ' ', a.zip_code) AS address,
                   p.tracking_number, p.status
            FROM Recipient r
            JOIN Package p ON r.recipient_id = p.recipient_id
            JOIN PackageTracking pt ON p.package_id = pt.package_id
            LEFT JOIN Address a ON r.address_id = a.address_id
            WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = %s)
              AND pt.location_type = 'TRUCK'
              AND pt.status IN ('IN_TRANSIT', 'OUT_FOR_DELIVERY')
              AND pt.timestamp = (
                  SELECT MAX(pt2.timestamp)
                  FROM PackageTracking pt2
                  WHERE pt2.package_id = p.package_id
              )
        """
        cursor.execute(query, (truck_number,))
        recipients = cursor.fetchall()
        
        print(f"\nRecipients with packages on truck {truck_number}:")
        if recipients:
            for r in recipients:
                print(f"  - {r['first_name']} {r['last_name']} - Package: {r['tracking_number']}")
        else:
            print("  No recipients found")
        
        # Last successful delivery
        query = """
            SELECT p.tracking_number, pt.timestamp, pt.notes,
                   c.first_name AS customer_first, c.last_name AS customer_last,
                   r.first_name AS recipient_first, r.last_name AS recipient_last
            FROM Package p
            JOIN PackageTracking pt ON p.package_id = pt.package_id
            JOIN Customer c ON p.customer_id = c.customer_id
            JOIN Recipient r ON p.recipient_id = r.recipient_id
            WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = %s)
              AND pt.status = 'DELIVERED'
              AND p.actual_delivery_date IS NOT NULL
            ORDER BY pt.timestamp DESC
            LIMIT 1
        """
        cursor.execute(query, (truck_number,))
        last_delivery = cursor.fetchone()
        
        print(f"\nLast successful delivery by truck {truck_number}:")
        if last_delivery:
            print(f"  Tracking: {last_delivery['tracking_number']}")
            print(f"  Customer: {last_delivery['customer_first']} {last_delivery['customer_last']}")
            print(f"  Recipient: {last_delivery['recipient_first']} {last_delivery['recipient_last']}")
            print(f"  Delivered: {last_delivery['timestamp']}")
        else:
            print("  No previous deliveries found")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def query_2_street_most_customers():
    """Query 2: Street with most customers"""
    print_separator("QUERY 2: Street with Most Customers")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
            SELECT 
                a.street_address AS street,
                COUNT(DISTINCT c.customer_id) AS customer_count,
                GROUP_CONCAT(DISTINCT CONCAT(c.first_name, ' ', c.last_name) SEPARATOR ', ') AS customers
            FROM Address a
            JOIN Customer c ON a.customer_id = c.customer_id
            WHERE a.street_address IS NOT NULL AND a.street_address != ''
            GROUP BY a.street_address
            ORDER BY customer_count DESC
            LIMIT 1
        """
        cursor.execute(query)
        result = cursor.fetchone()
        
        if result:
            print(f"Street: {result['street']}")
            print(f"Customer Count: {result['customer_count']}")
            print(f"Customers: {result['customers']}")
        else:
            print("No data found")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def query_3_late_deliveries():
    """Query 3: Packages not delivered on time"""
    print_separator("QUERY 3: Packages Not Delivered Within Promised Time")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
            SELECT p.tracking_number,
                   c.first_name AS customer_first, c.last_name AS customer_last,
                   r.first_name AS recipient_first, r.last_name AS recipient_last,
                   p.created_date, p.promised_delivery_date, p.actual_delivery_date,
                   p.status,
                   DATEDIFF(COALESCE(p.actual_delivery_date, CURDATE()), p.promised_delivery_date) AS days_late
            FROM Package p
            JOIN Customer c ON p.customer_id = c.customer_id
            JOIN Recipient r ON p.recipient_id = r.recipient_id
            WHERE p.promised_delivery_date IS NOT NULL
              AND (
                  (p.actual_delivery_date IS NOT NULL AND p.actual_delivery_date > p.promised_delivery_date)
                  OR
                  (p.actual_delivery_date IS NULL AND CURDATE() > p.promised_delivery_date AND p.status != 'DELIVERED')
              )
            ORDER BY days_late DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        if results:
            print(f"Found {len(results)} late package(s):\n")
            for pkg in results:
                print(f"Tracking: {pkg['tracking_number']}")
                print(f"  Customer: {pkg['customer_first']} {pkg['customer_last']}")
                print(f"  Recipient: {pkg['recipient_first']} {pkg['recipient_last']}")
                print(f"  Promised: {pkg['promised_delivery_date']}")
                print(f"  Actual: {pkg['actual_delivery_date'] or 'Not delivered'}")
                print(f"  Days Late: {pkg['days_late']}")
                print()
        else:
            print("No late deliveries found. All packages were delivered on time!")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def query_4_top_customers_packages():
    """Query 4: Customer with most packages in past year"""
    print_separator("QUERY 4: Customer with Most Packages (Past Year)")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
            SELECT c.customer_id, c.first_name, c.last_name, COUNT(p.package_id) AS total_packages
            FROM Customer c
            JOIN Package p ON c.customer_id = p.customer_id
            WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
            GROUP BY c.customer_id, c.first_name, c.last_name
            ORDER BY total_packages DESC
            LIMIT 1
        """
        cursor.execute(query)
        result = cursor.fetchone()
        
        if result:
            print(f"Customer: {result['first_name']} {result['last_name']} (ID: {result['customer_id']})")
            print(f"Total Packages: {result['total_packages']}")
        else:
            print("No data found")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def query_5_top_customers_spending():
    """Query 5: Customer with most spending in past year"""
    print_separator("QUERY 5: Customer with Most Spending (Past Year)")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
            SELECT c.customer_id, c.first_name, c.last_name, SUM(b.total_charge) AS total_spent
            FROM Customer c
            JOIN Billing b ON c.customer_id = b.customer_id
            JOIN Package p ON b.package_id = p.package_id
            WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
            GROUP BY c.customer_id, c.first_name, c.last_name
            ORDER BY total_spent DESC
            LIMIT 1
        """
        cursor.execute(query)
        result = cursor.fetchone()
        
        if result:
            print(f"Customer: {result['first_name']} {result['last_name']} (ID: {result['customer_id']})")
            print(f"Total Spent: ${float(result['total_spent']):.2f}")
        else:
            print("No data found")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def query_6_billing(customer_id=1):
    """Query 6: Generate bills for customers"""
    print_separator(f"QUERY 6: Billing for Customer {customer_id}")
    
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        # Simple bill
        print("A. Simple Bill (Customer, Address, Amount):")
        query = """
            SELECT c.customer_id, c.first_name, c.last_name,
                   CONCAT(a.street_address, ', ', a.city, ', ', a.state, ' ', a.zip_code) AS address,
                   SUM(b.total_charge) AS total_owed
            FROM Customer c
            LEFT JOIN Address a ON c.customer_id = a.customer_id AND a.is_primary = 1
            LEFT JOIN Billing b ON c.customer_id = b.customer_id AND b.is_paid = FALSE
            WHERE c.customer_id = %s
            GROUP BY c.customer_id, c.first_name, c.last_name, a.street_address, a.city, a.state, a.zip_code
        """
        cursor.execute(query, (customer_id,))
        result = cursor.fetchone()
        if result:
            print(f"  Customer: {result['first_name']} {result['last_name']}")
            print(f"  Address: {result['address']}")
            print(f"  Amount Owed: ${float(result['total_owed'] or 0):.2f}")
        
        # Bill by service type
        print("\nB. Bill by Service Type:")
        query = """
            SELECT st.service_name,
                   COUNT(b.billing_id) AS shipment_count,
                   SUM(b.total_charge) AS total_charge
            FROM Billing b
            JOIN ServiceType st ON b.service_id = st.service_id
            WHERE b.customer_id = %s AND b.is_paid = FALSE
            GROUP BY st.service_id, st.service_name
            ORDER BY total_charge DESC
        """
        cursor.execute(query, (customer_id,))
        results = cursor.fetchall()
        if results:
            for r in results:
                print(f"  {r['service_name']}: {r['shipment_count']} shipment(s), Total: ${float(r['total_charge']):.2f}")
        else:
            print("  No unpaid bills")
        
        # Itemized bill
        print("\nC. Itemized Bill:")
        query = """
            SELECT b.*, p.tracking_number, p.created_date, st.service_name
            FROM Billing b
            JOIN Package p ON b.package_id = p.package_id
            JOIN ServiceType st ON b.service_id = st.service_id
            WHERE b.customer_id = %s AND b.is_paid = FALSE
            ORDER BY p.created_date
        """
        cursor.execute(query, (customer_id,))
        results = cursor.fetchall()
        if results:
            total = 0
            for bill in results:
                total += float(bill['total_charge'])
                print(f"  {bill['tracking_number']}: {bill['service_name']} - ${float(bill['total_charge']):.2f}")
            print(f"\n  Total: ${total:.2f}")
        else:
            print("  No unpaid bills")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

def main():
    """Run all queries"""
    print("\n" + "=" * 80)
    print("  REQUIRED QUERIES TEST SCRIPT")
    print("  Package Delivery System - CSC 411/511")
    print("=" * 80)
    
    try:
        query_1_truck_crash('1721')
        query_2_street_most_customers()
        query_3_late_deliveries()
        query_4_top_customers_packages()
        query_5_top_customers_spending()
        query_6_billing(1)  # Test with customer ID 1
        
        print_separator("ALL QUERIES COMPLETED")
        print("All required queries have been executed successfully!")
        print("\nNote: You can take screenshots of these results for your submission.")
        
    except Exception as e:
        print(f"\nFatal Error: {e}")

if __name__ == '__main__':
    main()

