#!/usr/bin/env python3
"""
Package Delivery Company - Web Application Backend
CSC 411/511 Course Project
Flask web app for package tracking
"""

from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta
import os

app = Flask(__name__)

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

@app.route('/')
def index():
    """Serve the main web interface"""
    tracking_number = request.args.get('track', '')
    return render_template('index.html', tracking_number=tracking_number)

@app.route('/create-shipment')
def create_shipment_page():
    """Serve the create shipment page"""
    return render_template('create_shipment.html')

@app.route('/billing')
def billing_page():
    """Serve the billing page"""
    return render_template('billing.html')

@app.route('/reports')
def reports_page():
    """Serve the reports page"""
    return render_template('reports.html')

@app.route('/queries')
def queries_page():
    """Serve the queries testing page"""
    return render_template('queries.html')

@app.route('/api/track/<tracking_number>', methods=['GET'])
def track_package(tracking_number):
    """Track a package by tracking number"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get package information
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
            return jsonify({'error': 'Package not found'}), 404
        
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
        tracking_history = cursor.fetchall()
        
        # Convert datetime to strings for JSON
        for item in tracking_history:
            if item['timestamp']:
                item['timestamp'] = item['timestamp'].isoformat()
        
        if package['created_date']:
            package['created_date'] = package['created_date'].isoformat()
        if package['promised_delivery_date']:
            package['promised_delivery_date'] = package['promised_delivery_date'].isoformat()
        if package['actual_delivery_date']:
            package['actual_delivery_date'] = package['actual_delivery_date'].isoformat()
        
        return jsonify({
            'package': package,
            'tracking_history': tracking_history
        })
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/shipment', methods=['POST'])
def create_shipment():
    """Create a new shipment"""
    data = request.json
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        
        # Generate tracking number
        year = datetime.now().year
        cursor.execute("SELECT COUNT(*) FROM Package WHERE YEAR(created_date) = %s", (year,))
        count = cursor.fetchone()[0]
        tracking_number = f"TRK-{year}-{str(count + 1).zfill(3)}"
        
        # Calculate promised delivery date based on service type
        cursor.execute("SELECT delivery_days FROM ServiceType WHERE service_id = %s", 
                      (data['service_id'],))
        delivery_days = cursor.fetchone()[0]
        promised_date = datetime.now() + timedelta(days=delivery_days)
        
        # Insert package
        insert_query = """
            INSERT INTO Package (tracking_number, customer_id, recipient_id, service_id,
                               package_type_id, weight_kg, declared_value, contents_description,
                               is_hazardous, is_international, created_date, promised_delivery_date, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'PENDING')
        """
        cursor.execute(insert_query, (
            tracking_number,
            data['customer_id'],
            data['recipient_id'],
            data['service_id'],
            data['package_type_id'],
            data['weight_kg'],
            data.get('declared_value'),
            data.get('contents'),
            data.get('is_hazardous', False),
            data.get('is_international', False),
            datetime.now(),
            promised_date
        ))
        
        package_id = cursor.lastrowid
        
        # Create initial tracking record
        cursor.execute("""
            INSERT INTO PackageTracking (package_id, location_type, warehouse_id, status, timestamp, notes)
            VALUES (%s, 'WAREHOUSE', 1, 'PENDING', %s, 'Package received at warehouse')
        """, (package_id, datetime.now()))
        
        # Calculate billing
        cursor.execute("""
            SELECT base_price, price_per_kg FROM ServiceType WHERE service_id = %s
        """, (data['service_id'],))
        service = cursor.fetchone()
        base_charge = float(service[0])
        weight_charge = float(service[1]) * float(data['weight_kg'])
        total_charge = base_charge + weight_charge
        
        # Get customer type to determine payment method
        cursor.execute("SELECT customer_type FROM Customer WHERE customer_id = %s", 
                      (data['customer_id'],))
        customer_type = cursor.fetchone()[0]
        payment_method = 'ACCOUNT' if customer_type == 'CONTRACT' else 'CREDIT_CARD'
        
        # Create billing record
        billing_month = datetime.now().month if payment_method == 'ACCOUNT' else None
        billing_year = datetime.now().year if payment_method == 'ACCOUNT' else None
        
        cursor.execute("""
            INSERT INTO Billing (package_id, customer_id, service_id, base_charge, weight_charge,
                               total_charge, payment_method, billing_month, billing_year, is_paid)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (package_id, data['customer_id'], data['service_id'], base_charge, weight_charge,
              total_charge, payment_method, billing_month, billing_year,
              payment_method != 'ACCOUNT'))
        
        conn.commit()
        
        return jsonify({
            'success': True,
            'tracking_number': tracking_number,
            'package_id': package_id,
            'total_charge': float(total_charge)
        })
    
    except Error as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/billing/<int:customer_id>', methods=['GET'])
def get_billing(customer_id):
    """Get billing information for a customer"""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        if month and year:
            # Monthly billing for contract customers
            query = """
                SELECT b.*, p.tracking_number, p.created_date, st.service_name
                FROM Billing b
                JOIN Package p ON b.package_id = p.package_id
                JOIN ServiceType st ON b.service_id = st.service_id
                WHERE b.customer_id = %s AND b.billing_month = %s AND b.billing_year = %s
                ORDER BY p.created_date
            """
            cursor.execute(query, (customer_id, month, year))
        else:
            # All unpaid bills
            query = """
                SELECT b.*, p.tracking_number, p.created_date, st.service_name
                FROM Billing b
                JOIN Package p ON b.package_id = p.package_id
                JOIN ServiceType st ON b.service_id = st.service_id
                WHERE b.customer_id = %s AND b.is_paid = FALSE
                ORDER BY p.created_date
            """
            cursor.execute(query, (customer_id,))
        
        bills = cursor.fetchall()
        
        # Convert datetime to strings
        for bill in bills:
            if bill['created_date']:
                bill['created_date'] = bill['created_date'].isoformat()
            if bill.get('payment_date'):
                bill['payment_date'] = bill['payment_date'].isoformat()
        
        return jsonify({'bills': bills})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/reports/top-customers', methods=['GET'])
def top_customers():
    """Get top customers by number of packages"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT c.customer_id, c.first_name, c.last_name, COUNT(p.package_id) AS total_packages
            FROM Customer c
            JOIN Package p ON c.customer_id = p.customer_id
            WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
            GROUP BY c.customer_id, c.first_name, c.last_name
            ORDER BY total_packages DESC
            LIMIT 10
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return jsonify({'customers': results})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/reports/top-spenders', methods=['GET'])
def top_spenders():
    """Get top customers by spending"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT c.customer_id, c.first_name, c.last_name, SUM(b.total_charge) AS total_spent
            FROM Customer c
            JOIN Billing b ON c.customer_id = b.customer_id
            JOIN Package p ON b.package_id = p.package_id
            WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
            GROUP BY c.customer_id, c.first_name, c.last_name
            ORDER BY total_spent DESC
            LIMIT 10
        """
        cursor.execute(query)
        results = cursor.fetchall()
        # Convert Decimal to float for JSON
        for r in results:
            r['total_spent'] = float(r['total_spent'])
        return jsonify({'customers': results})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/dropdown-data', methods=['GET'])
def get_dropdown_data():
    """Get data for dropdown menus"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get customers
        cursor.execute("SELECT customer_id, first_name, last_name, customer_type FROM Customer ORDER BY last_name, first_name")
        customers = cursor.fetchall()
        
        # Get recipients
        cursor.execute("SELECT recipient_id, first_name, last_name FROM Recipient ORDER BY last_name, first_name")
        recipients = cursor.fetchall()
        
        # Get service types
        cursor.execute("SELECT service_id, service_name, delivery_days, base_price, price_per_kg FROM ServiceType ORDER BY service_name")
        services = cursor.fetchall()
        # Convert Decimal to float for JSON
        for service in services:
            service['base_price'] = float(service['base_price'])
            service['price_per_kg'] = float(service['price_per_kg'])
        
        # Get package types
        cursor.execute("SELECT package_type_id, type_name FROM PackageType ORDER BY type_name")
        package_types = cursor.fetchall()
        
        return jsonify({
            'customers': customers,
            'recipients': recipients,
            'services': services,
            'package_types': package_types
        })
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/queries/truck-crash/<truck_number>', methods=['GET'])
def truck_crash_scenario(truck_number):
    """Find all customers, recipients, and last successful delivery for a truck crash scenario"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Find all customers who had a package on the truck at crash time
        # Assuming crash time is current time, find packages currently on truck
        customers_query = """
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
        cursor.execute(customers_query, (truck_number,))
        customers = cursor.fetchall()
        
        # Find all recipients who had a package on the truck
        recipients_query = """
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
        cursor.execute(recipients_query, (truck_number,))
        recipients = cursor.fetchall()
        
        # Find last successful delivery by that truck prior to crash
        last_delivery_query = """
            SELECT p.tracking_number, p.package_id, pt.timestamp, pt.notes,
                   c.first_name AS customer_first, c.last_name AS customer_last,
                   r.first_name AS recipient_first, r.last_name AS recipient_last,
                   p.actual_delivery_date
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
        cursor.execute(last_delivery_query, (truck_number,))
        last_delivery = cursor.fetchone()
        
        # Convert datetime to strings
        if last_delivery and last_delivery.get('timestamp'):
            last_delivery['timestamp'] = last_delivery['timestamp'].isoformat()
        if last_delivery and last_delivery.get('actual_delivery_date'):
            last_delivery['actual_delivery_date'] = last_delivery['actual_delivery_date'].isoformat()
        
        return jsonify({
            'truck_number': truck_number,
            'customers_affected': customers,
            'recipients_affected': recipients,
            'last_successful_delivery': last_delivery
        })
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/queries/street-most-customers', methods=['GET'])
def street_most_customers():
    """Find the street with the most customers"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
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
        
        return jsonify({'street': result})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/queries/late-deliveries', methods=['GET'])
def late_deliveries():
    """Find packages that were not delivered within the promised time"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT p.tracking_number, p.package_id,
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
        
        # Convert datetime to strings
        for r in results:
            if r['created_date']:
                r['created_date'] = r['created_date'].isoformat()
            if r['promised_delivery_date']:
                r['promised_delivery_date'] = r['promised_delivery_date'].isoformat()
            if r['actual_delivery_date']:
                r['actual_delivery_date'] = r['actual_delivery_date'].isoformat()
        
        return jsonify({'late_packages': results})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/billing/<int:customer_id>/simple', methods=['GET'])
def get_simple_bill(customer_id):
    """Get simple bill: customer, address, and amount owed"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get customer info with address
        query = """
            SELECT c.customer_id, c.first_name, c.last_name,
                   CONCAT(a.street_address, ', ', a.city, ', ', a.state, ' ', a.zip_code) AS address
            FROM Customer c
            LEFT JOIN Address a ON c.customer_id = a.customer_id AND a.is_primary = 1
            WHERE c.customer_id = %s
        """
        cursor.execute(query, (customer_id,))
        customer = cursor.fetchone()
        
        if not customer:
            return jsonify({'error': 'Customer not found'}), 404
        
        # Get total amount owed
        query = """
            SELECT SUM(total_charge) AS total_owed
            FROM Billing
            WHERE customer_id = %s AND is_paid = FALSE
        """
        cursor.execute(query, (customer_id,))
        result = cursor.fetchone()
        total_owed = float(result['total_owed']) if result['total_owed'] else 0.0
        
        return jsonify({
            'customer_id': customer['customer_id'],
            'customer_name': f"{customer['first_name']} {customer['last_name']}",
            'address': customer['address'] or 'No address on file',
            'total_owed': total_owed
        })
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

@app.route('/api/billing/<int:customer_id>/by-service', methods=['GET'])
def get_billing_by_service(customer_id):
    """Get bill listing charges by type of service"""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        if month and year:
            query = """
                SELECT st.service_name, st.service_id,
                       COUNT(b.billing_id) AS shipment_count,
                       SUM(b.base_charge) AS total_base_charge,
                       SUM(b.weight_charge) AS total_weight_charge,
                       SUM(b.total_charge) AS total_charge
                FROM Billing b
                JOIN ServiceType st ON b.service_id = st.service_id
                WHERE b.customer_id = %s 
                  AND b.billing_month = %s 
                  AND b.billing_year = %s
                GROUP BY st.service_id, st.service_name
                ORDER BY total_charge DESC
            """
            cursor.execute(query, (customer_id, month, year))
        else:
            query = """
                SELECT st.service_name, st.service_id,
                       COUNT(b.billing_id) AS shipment_count,
                       SUM(b.base_charge) AS total_base_charge,
                       SUM(b.weight_charge) AS total_weight_charge,
                       SUM(b.total_charge) AS total_charge
                FROM Billing b
                JOIN ServiceType st ON b.service_id = st.service_id
                WHERE b.customer_id = %s AND b.is_paid = FALSE
                GROUP BY st.service_id, st.service_name
                ORDER BY total_charge DESC
            """
            cursor.execute(query, (customer_id,))
        
        results = cursor.fetchall()
        
        # Convert Decimal to float
        for r in results:
            r['total_base_charge'] = float(r['total_base_charge']) if r['total_base_charge'] else 0.0
            r['total_weight_charge'] = float(r['total_weight_charge']) if r['total_weight_charge'] else 0.0
            r['total_charge'] = float(r['total_charge']) if r['total_charge'] else 0.0
        
        return jsonify({'billing_by_service': results})
    
    except Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)




