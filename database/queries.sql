-- Package Delivery Company - Required Queries
-- CSC 411/511 Course Project
-- This file contains all the queries requested by the client

USE package_delivery;

-- ============================================
-- QUERY 1: Truck 1721 Crash Scenario
-- ============================================

-- 1a. Find all customers who had a package on truck 1721 at the time of the crash
-- (Assuming crash happened on 2024-11-16 10:00:00)
SELECT DISTINCT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.phone,
    c.customer_type,
    p.tracking_number,
    p.package_id
FROM Customer c
JOIN Package p ON c.customer_id = p.customer_id
JOIN PackageTracking pt ON p.package_id = pt.package_id
WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = '1721')
  AND pt.status = 'OUT_FOR_DELIVERY'
  AND pt.timestamp <= '2024-11-16 10:00:00'
  AND NOT EXISTS (
      SELECT 1 FROM PackageTracking pt2 
      WHERE pt2.package_id = p.package_id 
        AND pt2.timestamp > pt.timestamp 
        AND pt2.timestamp <= '2024-11-16 10:00:00'
  )
ORDER BY c.last_name, c.first_name;

-- 1b. Find all recipients who had a package on truck 1721 at the time of the crash
SELECT DISTINCT 
    r.recipient_id,
    r.first_name,
    r.last_name,
    r.email,
    r.phone,
    p.tracking_number,
    p.package_id
FROM Recipient r
JOIN Package p ON r.recipient_id = p.recipient_id
JOIN PackageTracking pt ON p.package_id = pt.package_id
WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = '1721')
  AND pt.status = 'OUT_FOR_DELIVERY'
  AND pt.timestamp <= '2024-11-16 10:00:00'
  AND NOT EXISTS (
      SELECT 1 FROM PackageTracking pt2 
      WHERE pt2.package_id = pt.package_id 
        AND pt2.timestamp > pt.timestamp 
        AND pt2.timestamp <= '2024-11-16 10:00:00'
  )
ORDER BY r.last_name, r.first_name;

-- 1c. Find the last successful delivery by truck 1721 prior to the crash
SELECT 
    p.package_id,
    p.tracking_number,
    c.first_name AS customer_first_name,
    c.last_name AS customer_last_name,
    r.first_name AS recipient_first_name,
    r.last_name AS recipient_last_name,
    s.delivery_date,
    s.delivery_signature,
    pt.timestamp AS delivery_timestamp
FROM Package p
JOIN Customer c ON p.customer_id = c.customer_id
JOIN Recipient r ON p.recipient_id = r.recipient_id
JOIN Shipment s ON p.package_id = s.package_id
JOIN PackageTracking pt ON p.package_id = pt.package_id
WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = '1721')
  AND pt.status = 'DELIVERED'
  AND pt.timestamp < '2024-11-16 10:00:00'
ORDER BY pt.timestamp DESC
LIMIT 1;

-- ============================================
-- QUERY 2: Customer with Most Packages Shipped in Past Year
-- ============================================
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.customer_type,
    COUNT(p.package_id) AS total_packages
FROM Customer c
JOIN Package p ON c.customer_id = p.customer_id
WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
GROUP BY c.customer_id, c.first_name, c.last_name, c.email, c.customer_type
ORDER BY total_packages DESC
LIMIT 1;

-- ============================================
-- QUERY 3: Customer with Highest Spending in Past Year
-- ============================================
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.customer_type,
    SUM(b.total_charge) AS total_spent
FROM Customer c
JOIN Billing b ON c.customer_id = b.customer_id
JOIN Package p ON b.package_id = p.package_id
WHERE p.created_date >= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)
GROUP BY c.customer_id, c.first_name, c.last_name, c.email, c.customer_type
ORDER BY total_spent DESC
LIMIT 1;

-- ============================================
-- QUERY 4: Street with Most Customers
-- ============================================
SELECT 
    a.street_address,
    a.city,
    a.state,
    COUNT(DISTINCT a.customer_id) AS customer_count
FROM Address a
WHERE a.address_type IN ('BOTH', 'SHIPPING', 'BILLING')
GROUP BY a.street_address, a.city, a.state
ORDER BY customer_count DESC
LIMIT 1;

-- ============================================
-- QUERY 5: Packages Not Delivered Within Promised Time
-- ============================================
SELECT 
    p.package_id,
    p.tracking_number,
    c.first_name AS customer_first_name,
    c.last_name AS customer_last_name,
    r.first_name AS recipient_first_name,
    r.last_name AS recipient_last_name,
    p.promised_delivery_date,
    p.actual_delivery_date,
    TIMESTAMPDIFF(HOUR, p.promised_delivery_date, p.actual_delivery_date) AS hours_late,
    st.service_name,
    p.status
FROM Package p
JOIN Customer c ON p.customer_id = c.customer_id
JOIN Recipient r ON p.recipient_id = r.recipient_id
JOIN ServiceType st ON p.service_id = st.service_id
WHERE p.actual_delivery_date IS NOT NULL
  AND p.actual_delivery_date > p.promised_delivery_date
ORDER BY hours_late DESC;

-- ============================================
-- QUERY 6: Generate Monthly Bills
-- ============================================

-- 6a. Simple Bill: Customer, Address, and Amount Owed
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    a.street_address,
    a.city,
    a.state,
    a.zip_code,
    SUM(b.total_charge) AS total_amount_owed
FROM Customer c
JOIN Address a ON c.customer_id = a.customer_id AND a.address_type IN ('BOTH', 'BILLING') AND a.is_primary = TRUE
JOIN Billing b ON c.customer_id = b.customer_id
WHERE b.billing_month = 11  -- November 2024
  AND b.billing_year = 2024
  AND b.is_paid = FALSE
  AND b.payment_method = 'ACCOUNT'
GROUP BY c.customer_id, c.first_name, c.last_name, a.street_address, a.city, a.state, a.zip_code
ORDER BY c.last_name, c.first_name;

-- 6b. Bill Listing Charges by Type of Service
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.account_number,
    st.service_name,
    COUNT(b.billing_id) AS number_of_shipments,
    SUM(b.total_charge) AS total_charge_for_service
FROM Customer c
JOIN Billing b ON c.customer_id = b.customer_id
JOIN ServiceType st ON b.service_id = st.service_id
WHERE b.billing_month = 11  -- November 2024
  AND b.billing_year = 2024
  AND b.is_paid = FALSE
  AND b.payment_method = 'ACCOUNT'
GROUP BY c.customer_id, c.first_name, c.last_name, c.account_number, st.service_name
ORDER BY c.last_name, c.first_name, st.service_name;

-- 6c. Itemized Billing: Each Individual Shipment and Charges
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.account_number,
    p.tracking_number,
    p.created_date AS shipment_date,
    st.service_name,
    pt.type_name AS package_type,
    p.weight_kg,
    b.base_charge,
    b.weight_charge,
    b.additional_charges,
    b.total_charge
FROM Customer c
JOIN Billing b ON c.customer_id = b.customer_id
JOIN Package p ON b.package_id = p.package_id
JOIN ServiceType st ON b.service_id = st.service_id
JOIN PackageType pt ON p.package_type_id = pt.package_type_id
WHERE b.billing_month = 11  -- November 2024
  AND b.billing_year = 2024
  AND b.is_paid = FALSE
  AND b.payment_method = 'ACCOUNT'
ORDER BY c.last_name, c.first_name, p.created_date;

-- ============================================
-- ADDITIONAL USEFUL QUERIES FOR TESTING
-- ============================================

-- Count packages per table (for verification)
SELECT 'Customer' AS table_name, COUNT(*) AS count FROM Customer
UNION ALL
SELECT 'Package', COUNT(*) FROM Package
UNION ALL
SELECT 'Billing', COUNT(*) FROM Billing
UNION ALL
SELECT 'PackageTracking', COUNT(*) FROM PackageTracking
UNION ALL
SELECT 'Truck', COUNT(*) FROM Truck
UNION ALL
SELECT 'Warehouse', COUNT(*) FROM Warehouse;

-- View all packages on truck 1721 (for verification)
SELECT 
    p.package_id,
    p.tracking_number,
    pt.timestamp,
    pt.status,
    pt.notes
FROM Package p
JOIN PackageTracking pt ON p.package_id = pt.package_id
WHERE pt.truck_id = (SELECT truck_id FROM Truck WHERE truck_number = '1721')
ORDER BY pt.timestamp DESC;




