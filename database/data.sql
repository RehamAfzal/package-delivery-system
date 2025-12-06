-- Package Delivery Company - Sample Data
-- CSC 411/511 Course Project
-- This script populates the database with realistic test data

USE package_delivery;

-- ============================================
-- SERVICE TYPES
-- ============================================
INSERT INTO ServiceType (service_name, delivery_days, base_price, price_per_kg, description) VALUES
('Overnight Express', 1, 25.00, 2.50, 'Next business day delivery'),
('Second Day', 2, 15.00, 1.75, 'Delivery within 2 business days'),
('Standard Ground', 5, 8.00, 1.00, 'Standard ground shipping, 5-7 business days'),
('International Express', 3, 45.00, 5.00, 'International express delivery'),
('International Standard', 10, 25.00, 3.00, 'International standard shipping');

-- ============================================
-- PACKAGE TYPES
-- ============================================
INSERT INTO PackageType (type_name, max_weight_kg, max_dimensions, base_price) VALUES
('Flat Envelope', 0.5, '12x9 inches', 5.00),
('Small Box', 5.0, '12x12x12 inches', 8.00),
('Medium Box', 15.0, '18x18x18 inches', 12.00),
('Large Box', 30.0, '24x24x24 inches', 18.00),
('Oversized', 50.0, 'Custom', 25.00);

-- ============================================
-- CUSTOMERS
-- ============================================
INSERT INTO Customer (first_name, last_name, email, phone, customer_type, account_number, credit_card_number, created_date) VALUES
-- Contract customers
('John', 'Smith', 'john.smith@email.com', '555-0101', 'CONTRACT', 'ACC-001', NULL, '2023-01-15'),
('Sarah', 'Johnson', 'sarah.j@email.com', '555-0102', 'CONTRACT', 'ACC-002', NULL, '2023-02-20'),
('Michael', 'Brown', 'm.brown@email.com', '555-0103', 'CONTRACT', 'ACC-003', NULL, '2023-03-10'),
('Emily', 'Davis', 'emily.davis@email.com', '555-0104', 'CONTRACT', 'ACC-004', NULL, '2023-04-05'),
('David', 'Wilson', 'd.wilson@email.com', '555-0105', 'CONTRACT', 'ACC-005', NULL, '2023-05-12'),
-- One-time customers
('Lisa', 'Anderson', 'lisa.a@email.com', '555-0201', 'ONETIME', NULL, '4532-1234-5678-9010', '2024-01-10'),
('Robert', 'Taylor', 'r.taylor@email.com', '555-0202', 'ONETIME', NULL, '5555-1234-5678-9010', '2024-02-15'),
('Jennifer', 'Martinez', 'j.martinez@email.com', '555-0203', 'ONETIME', NULL, '6011-1234-5678-9010', '2024-03-20'),
('William', 'Garcia', 'w.garcia@email.com', '555-0204', 'ONETIME', NULL, '3782-1234-5678-9010', '2024-04-25'),
('Amanda', 'Lee', 'a.lee@email.com', '555-0205', 'ONETIME', NULL, '4111-1234-5678-9010', '2024-05-30');

-- ============================================
-- ADDRESSES
-- ============================================
-- Addresses for contract customers
INSERT INTO Address (customer_id, street_address, city, state, zip_code, country, address_type, is_primary) VALUES
(1, '123 Main Street', 'New York', 'NY', '10001', 'USA', 'BOTH', TRUE),
(1, '456 Business Ave', 'New York', 'NY', '10002', 'USA', 'SHIPPING', FALSE),
(2, '789 Oak Boulevard', 'Los Angeles', 'CA', '90001', 'USA', 'BOTH', TRUE),
(3, '321 Elm Street', 'Chicago', 'IL', '60601', 'USA', 'BOTH', TRUE),
(4, '654 Pine Avenue', 'Houston', 'TX', '77001', 'USA', 'BOTH', TRUE),
(5, '987 Maple Drive', 'Phoenix', 'AZ', '85001', 'USA', 'BOTH', TRUE),
-- Addresses for one-time customers
(6, '111 First Street', 'Boston', 'MA', '02101', 'USA', 'BOTH', TRUE),
(7, '222 Second Avenue', 'Seattle', 'WA', '98101', 'USA', 'BOTH', TRUE),
(8, '333 Third Boulevard', 'Miami', 'FL', '33101', 'USA', 'BOTH', TRUE),
(9, '444 Fourth Street', 'Denver', 'CO', '80201', 'USA', 'BOTH', TRUE),
(10, '555 Fifth Avenue', 'Portland', 'OR', '97201', 'USA', 'BOTH', TRUE);

-- Warehouse addresses (using customer_id = NULL, but we'll create separate addresses)
-- Note: We need addresses for warehouses, so we'll create them with a dummy customer first
-- Actually, let's create warehouse addresses separately
INSERT INTO Address (customer_id, street_address, city, state, zip_code, country, address_type, is_primary) VALUES
(1, '1000 Distribution Center Way', 'Newark', 'NJ', '07101', 'USA', 'SHIPPING', FALSE),
(1, '2000 Logistics Park Drive', 'Atlanta', 'GA', '30301', 'USA', 'SHIPPING', FALSE),
(1, '3000 Freight Terminal Road', 'Dallas', 'TX', '75201', 'USA', 'SHIPPING', FALSE),
(1, '4000 Cargo Hub Boulevard', 'Kansas City', 'MO', '64101', 'USA', 'SHIPPING', FALSE);

-- ============================================
-- WAREHOUSES
-- ============================================
INSERT INTO Warehouse (warehouse_code, name, address_id, capacity) VALUES
('WH-NJ-001', 'Newark Distribution Center', 11, 10000),
('WH-GA-001', 'Atlanta Logistics Hub', 12, 15000),
('WH-TX-001', 'Dallas Freight Terminal', 13, 12000),
('WH-MO-001', 'Kansas City Cargo Hub', 14, 8000);

-- ============================================
-- TRUCKS
-- ============================================
INSERT INTO Truck (truck_number, license_plate, capacity_kg, current_warehouse_id, is_active) VALUES
('1721', 'NY-1721', 5000.00, 1, TRUE),
('1722', 'NY-1722', 5000.00, 1, TRUE),
('1723', 'CA-1723', 5000.00, 2, TRUE),
('1724', 'TX-1724', 7500.00, 3, TRUE),
('1725', 'GA-1725', 5000.00, 2, TRUE),
('1726', 'MO-1726', 5000.00, 4, TRUE),
('1727', 'NY-1727', 7500.00, 1, TRUE),
('1728', 'CA-1728', 5000.00, 2, TRUE);

-- ============================================
-- EMPLOYEES
-- ============================================
INSERT INTO Employee (first_name, last_name, email, phone, employee_type, hire_date) VALUES
('James', 'Driver', 'j.driver@delivery.com', '555-1001', 'DRIVER', '2022-01-10'),
('Patricia', 'Wheels', 'p.wheels@delivery.com', '555-1002', 'DRIVER', '2022-02-15'),
('Richard', 'Haul', 'r.haul@delivery.com', '555-1003', 'DRIVER', '2022-03-20'),
('Susan', 'Route', 's.route@delivery.com', '555-1004', 'DRIVER', '2022-04-25'),
('Thomas', 'Cargo', 't.cargo@delivery.com', '555-1005', 'DRIVER', '2022-05-30'),
('Nancy', 'Warehouse', 'n.warehouse@delivery.com', '555-2001', 'WAREHOUSE_STAFF', '2021-06-01'),
('Charles', 'Stock', 'c.stock@delivery.com', '555-2002', 'WAREHOUSE_STAFF', '2021-07-15'),
('Betty', 'Manager', 'b.manager@delivery.com', '555-3001', 'MANAGER', '2020-01-01'),
('Daniel', 'Admin', 'd.admin@delivery.com', '555-4001', 'ADMIN', '2019-01-01');

-- ============================================
-- TRUCK ASSIGNMENTS
-- ============================================
INSERT INTO TruckAssignment (truck_id, employee_id, assignment_date, end_date, is_active) VALUES
(1, 1, '2024-01-01', NULL, TRUE),
(2, 2, '2024-01-01', NULL, TRUE),
(3, 3, '2024-01-01', NULL, TRUE),
(4, 4, '2024-01-01', NULL, TRUE),
(5, 5, '2024-01-01', NULL, TRUE);

-- ============================================
-- RECIPIENTS
-- ============================================
INSERT INTO Recipient (first_name, last_name, email, phone, address_id) VALUES
('Alice', 'Receiver', 'alice.r@email.com', '555-0301', 1),
('Bob', 'Getmail', 'bob.g@email.com', '555-0302', 3),
('Carol', 'Delivered', 'carol.d@email.com', '555-0303', 4),
('Dan', 'Package', 'dan.p@email.com', '555-0304', 5),
('Eve', 'Mailbox', 'eve.m@email.com', '555-0305', 6),
('Frank', 'Home', 'frank.h@email.com', '555-0306', 7),
('Grace', 'Office', 'grace.o@email.com', '555-0307', 8),
('Henry', 'Business', 'henry.b@email.com', '555-0308', 9),
('Ivy', 'Residence', 'ivy.r@email.com', '555-0309', 10),
('Jack', 'Address', 'jack.a@email.com', '555-0310', 1);

-- ============================================
-- PACKAGES (with dates spanning past year)
-- ============================================
-- Packages from 2024 (past year)
INSERT INTO Package (tracking_number, customer_id, recipient_id, service_id, package_type_id, weight_kg, declared_value, contents_description, is_hazardous, is_international, customs_declaration, created_date, promised_delivery_date, actual_delivery_date, status) VALUES
-- 2024 packages
('TRK-2024-001', 1, 1, 1, 2, 2.5, 150.00, 'Electronics', FALSE, FALSE, NULL, '2024-11-01 08:00:00', '2024-11-02 17:00:00', '2024-11-02 14:30:00', 'DELIVERED'),
('TRK-2024-002', 1, 2, 2, 3, 5.0, 200.00, 'Clothing', FALSE, FALSE, NULL, '2024-11-05 09:00:00', '2024-11-07 17:00:00', '2024-11-07 16:00:00', 'DELIVERED'),
('TRK-2024-003', 2, 3, 1, 2, 1.5, 100.00, 'Documents', FALSE, FALSE, NULL, '2024-10-15 10:00:00', '2024-10-16 17:00:00', '2024-10-16 15:00:00', 'DELIVERED'),
('TRK-2024-004', 2, 4, 3, 3, 8.0, 300.00, 'Books', FALSE, FALSE, NULL, '2024-10-20 11:00:00', '2024-10-25 17:00:00', '2024-10-26 10:00:00', 'DELIVERED'),
('TRK-2024-005', 3, 5, 2, 2, 3.0, 250.00, 'Electronics', FALSE, FALSE, NULL, '2024-09-10 08:00:00', '2024-09-12 17:00:00', '2024-09-12 13:00:00', 'DELIVERED'),
('TRK-2024-006', 3, 6, 1, 1, 0.3, 50.00, 'Documents', FALSE, FALSE, NULL, '2024-11-10 09:00:00', '2024-11-11 17:00:00', NULL, 'OUT_FOR_DELIVERY'),
('TRK-2024-007', 4, 7, 3, 4, 12.0, 500.00, 'Furniture parts', FALSE, FALSE, NULL, '2024-08-15 10:00:00', '2024-08-22 17:00:00', '2024-08-23 11:00:00', 'DELIVERED'),
('TRK-2024-008', 4, 8, 2, 3, 6.0, 400.00, 'Clothing', FALSE, FALSE, NULL, '2024-11-12 08:00:00', '2024-11-14 17:00:00', NULL, 'IN_TRANSIT'),
('TRK-2024-009', 5, 9, 1, 2, 2.0, 180.00, 'Electronics', FALSE, FALSE, NULL, '2024-07-20 09:00:00', '2024-07-21 17:00:00', '2024-07-21 16:00:00', 'DELIVERED'),
('TRK-2024-010', 5, 10, 4, 2, 1.5, 200.00, 'Electronics', FALSE, TRUE, 'Electronics, value $200', '2024-06-10 10:00:00', '2024-06-13 17:00:00', '2024-06-13 14:00:00', 'DELIVERED'),
-- More packages for variety
('TRK-2024-011', 1, 1, 1, 2, 2.5, 150.00, 'Electronics', FALSE, FALSE, NULL, '2024-05-01 08:00:00', '2024-05-02 17:00:00', '2024-05-02 15:00:00', 'DELIVERED'),
('TRK-2024-012', 1, 2, 2, 3, 5.0, 200.00, 'Clothing', FALSE, FALSE, NULL, '2024-04-15 09:00:00', '2024-04-17 17:00:00', '2024-04-17 16:00:00', 'DELIVERED'),
('TRK-2024-013', 2, 3, 3, 2, 3.0, 120.00, 'Books', FALSE, FALSE, NULL, '2024-03-20 10:00:00', '2024-03-27 17:00:00', '2024-03-28 10:00:00', 'DELIVERED'),
('TRK-2024-014', 2, 4, 1, 1, 0.5, 75.00, 'Documents', FALSE, FALSE, NULL, '2024-02-10 11:00:00', '2024-02-11 17:00:00', '2024-02-11 14:00:00', 'DELIVERED'),
('TRK-2024-015', 3, 5, 2, 3, 7.0, 350.00, 'Electronics', FALSE, FALSE, NULL, '2024-01-15 08:00:00', '2024-01-17 17:00:00', '2024-01-17 15:00:00', 'DELIVERED'),
-- One-time customer packages
('TRK-2024-016', 6, 1, 3, 2, 2.0, 100.00, 'Return item', FALSE, FALSE, NULL, '2024-11-08 09:00:00', '2024-11-13 17:00:00', NULL, 'IN_TRANSIT'),
('TRK-2024-017', 7, 2, 1, 1, 0.3, 50.00, 'Documents', FALSE, FALSE, NULL, '2024-10-25 10:00:00', '2024-10-26 17:00:00', '2024-10-26 16:00:00', 'DELIVERED'),
('TRK-2024-018', 8, 3, 2, 2, 3.5, 200.00, 'Clothing', FALSE, FALSE, NULL, '2024-09-30 11:00:00', '2024-10-02 17:00:00', '2024-10-02 14:00:00', 'DELIVERED'),
('TRK-2024-019', 9, 4, 3, 3, 6.0, 300.00, 'Books', FALSE, FALSE, NULL, '2024-08-20 08:00:00', '2024-08-27 17:00:00', '2024-08-28 11:00:00', 'DELIVERED'),
('TRK-2024-020', 10, 5, 1, 2, 1.8, 150.00, 'Electronics', FALSE, FALSE, NULL, '2024-07-15 09:00:00', '2024-07-16 17:00:00', '2024-07-16 15:00:00', 'DELIVERED'),
-- Packages on truck 1721 (for crash scenario)
('TRK-2024-021', 1, 6, 1, 2, 2.0, 120.00, 'Electronics', FALSE, FALSE, NULL, '2024-11-15 08:00:00', '2024-11-16 17:00:00', NULL, 'OUT_FOR_DELIVERY'),
('TRK-2024-022', 2, 7, 2, 3, 4.5, 180.00, 'Clothing', FALSE, FALSE, NULL, '2024-11-15 09:00:00', '2024-11-17 17:00:00', NULL, 'OUT_FOR_DELIVERY'),
('TRK-2024-023', 3, 8, 1, 1, 0.4, 60.00, 'Documents', FALSE, FALSE, NULL, '2024-11-15 10:00:00', '2024-11-16 17:00:00', NULL, 'OUT_FOR_DELIVERY'),
-- Late delivery packages
('TRK-2024-024', 4, 9, 2, 2, 3.0, 200.00, 'Electronics', FALSE, FALSE, NULL, '2024-10-01 08:00:00', '2024-10-03 17:00:00', '2024-10-04 10:00:00', 'DELIVERED'),
('TRK-2024-025', 5, 10, 3, 3, 8.0, 400.00, 'Books', FALSE, FALSE, NULL, '2024-09-05 09:00:00', '2024-09-12 17:00:00', '2024-09-14 11:00:00', 'DELIVERED');

-- ============================================
-- PACKAGE TRACKING
-- ============================================
-- Tracking history for packages
INSERT INTO PackageTracking (package_id, location_type, warehouse_id, truck_id, status, timestamp, notes) VALUES
-- Package 1 (delivered)
(1, 'WAREHOUSE', 1, NULL, 'PENDING', '2024-11-01 08:00:00', 'Package received at warehouse'),
(1, 'TRUCK', NULL, 1, 'IN_TRANSIT', '2024-11-01 14:00:00', 'Loaded onto truck 1721'),
(1, 'TRUCK', NULL, 1, 'OUT_FOR_DELIVERY', '2024-11-02 08:00:00', 'Out for delivery'),
(1, 'TRUCK', NULL, 1, 'DELIVERED', '2024-11-02 14:30:00', 'Delivered and signed'),
-- Package 21 (on truck 1721 - for crash scenario)
(21, 'WAREHOUSE', 1, NULL, 'PENDING', '2024-11-15 08:00:00', 'Package received at warehouse'),
(21, 'TRUCK', NULL, 1, 'IN_TRANSIT', '2024-11-15 14:00:00', 'Loaded onto truck 1721'),
(21, 'TRUCK', NULL, 1, 'OUT_FOR_DELIVERY', '2024-11-16 08:00:00', 'Out for delivery'),
-- Package 22 (on truck 1721)
(22, 'WAREHOUSE', 2, NULL, 'PENDING', '2024-11-15 09:00:00', 'Package received at warehouse'),
(22, 'TRUCK', NULL, 1, 'IN_TRANSIT', '2024-11-15 15:00:00', 'Loaded onto truck 1721'),
(22, 'TRUCK', NULL, 1, 'OUT_FOR_DELIVERY', '2024-11-16 08:00:00', 'Out for delivery'),
-- Package 23 (on truck 1721)
(23, 'WAREHOUSE', 1, NULL, 'PENDING', '2024-11-15 10:00:00', 'Package received at warehouse'),
(23, 'TRUCK', NULL, 1, 'IN_TRANSIT', '2024-11-15 16:00:00', 'Loaded onto truck 1721'),
(23, 'TRUCK', NULL, 1, 'OUT_FOR_DELIVERY', '2024-11-16 08:00:00', 'Out for delivery'),
-- Last successful delivery by truck 1721 (before crash)
(1, 'TRUCK', NULL, 1, 'DELIVERED', '2024-11-02 14:30:00', 'Last successful delivery before crash');

-- ============================================
-- SHIPMENTS
-- ============================================
INSERT INTO Shipment (package_id, truck_id, warehouse_id, pickup_date, delivery_date, delivery_signature, delivery_notes) VALUES
(1, 1, 1, '2024-11-01 08:00:00', '2024-11-02 14:30:00', 'Alice Receiver', 'Delivered to front door'),
(2, 2, 2, '2024-11-05 09:00:00', '2024-11-07 16:00:00', 'Bob Getmail', 'Delivered to reception'),
(3, 1, 1, '2024-10-15 10:00:00', '2024-10-16 15:00:00', 'Carol Delivered', 'Signed by recipient'),
(4, 3, 2, '2024-10-20 11:00:00', '2024-10-26 10:00:00', 'Dan Package', 'Left at door'),
(5, 4, 3, '2024-09-10 08:00:00', '2024-09-12 13:00:00', 'Eve Mailbox', 'Delivered'),
(21, 1, 1, '2024-11-15 08:00:00', NULL, NULL, 'On truck 1721'),
(22, 1, 2, '2024-11-15 09:00:00', NULL, NULL, 'On truck 1721'),
(23, 1, 1, '2024-11-15 10:00:00', NULL, NULL, 'On truck 1721');

-- ============================================
-- BILLING
-- ============================================
-- Calculate charges based on service type and weight
INSERT INTO Billing (package_id, customer_id, service_id, base_charge, weight_charge, additional_charges, total_charge, payment_method, payment_date, billing_month, billing_year, is_paid) VALUES
-- Contract customer bills (monthly billing, not paid yet for current month)
(1, 1, 1, 25.00, 6.25, 0.00, 31.25, 'ACCOUNT', NULL, 11, 2024, FALSE),
(2, 1, 2, 15.00, 8.75, 0.00, 23.75, 'ACCOUNT', NULL, 11, 2024, FALSE),
(11, 1, 1, 25.00, 6.25, 0.00, 31.25, 'ACCOUNT', '2024-05-15 10:00:00', 5, 2024, TRUE),
(12, 1, 2, 15.00, 8.75, 0.00, 23.75, 'ACCOUNT', '2024-04-20 10:00:00', 4, 2024, TRUE),
(3, 2, 1, 25.00, 3.75, 0.00, 28.75, 'ACCOUNT', '2024-10-20 10:00:00', 10, 2024, TRUE),
(4, 2, 3, 8.00, 8.00, 0.00, 16.00, 'ACCOUNT', '2024-10-25 10:00:00', 10, 2024, TRUE),
(13, 2, 3, 8.00, 3.00, 0.00, 11.00, 'ACCOUNT', '2024-03-25 10:00:00', 3, 2024, TRUE),
(14, 2, 1, 25.00, 1.25, 0.00, 26.25, 'ACCOUNT', '2024-02-15 10:00:00', 2, 2024, TRUE),
(5, 3, 2, 15.00, 5.25, 0.00, 20.25, 'ACCOUNT', '2024-09-15 10:00:00', 9, 2024, TRUE),
(15, 3, 2, 15.00, 12.25, 0.00, 27.25, 'ACCOUNT', '2024-01-20 10:00:00', 1, 2024, TRUE),
(6, 3, 1, 25.00, 0.75, 0.00, 25.75, 'ACCOUNT', NULL, 11, 2024, FALSE),
(7, 4, 3, 8.00, 12.00, 0.00, 20.00, 'ACCOUNT', '2024-08-25 10:00:00', 8, 2024, TRUE),
(8, 4, 2, 15.00, 10.50, 0.00, 25.50, 'ACCOUNT', NULL, 11, 2024, FALSE),
(9, 5, 1, 25.00, 5.00, 0.00, 30.00, 'ACCOUNT', '2024-07-25 10:00:00', 7, 2024, TRUE),
(10, 5, 4, 45.00, 7.50, 0.00, 52.50, 'ACCOUNT', '2024-06-15 10:00:00', 6, 2024, TRUE),
(24, 4, 2, 15.00, 5.25, 0.00, 20.25, 'ACCOUNT', '2024-10-10 10:00:00', 10, 2024, TRUE),
(25, 5, 3, 8.00, 8.00, 0.00, 16.00, 'ACCOUNT', '2024-09-20 10:00:00', 9, 2024, TRUE),
-- One-time customer bills (credit card, paid immediately)
(16, 6, 3, 8.00, 2.00, 0.00, 10.00, 'CREDIT_CARD', '2024-11-08 09:00:00', NULL, NULL, TRUE),
(17, 7, 1, 25.00, 0.75, 0.00, 25.75, 'CREDIT_CARD', '2024-10-25 10:00:00', NULL, NULL, TRUE),
(18, 8, 2, 15.00, 6.13, 0.00, 21.13, 'CREDIT_CARD', '2024-09-30 11:00:00', NULL, NULL, TRUE),
(19, 9, 3, 8.00, 6.00, 0.00, 14.00, 'CREDIT_CARD', '2024-08-20 08:00:00', NULL, NULL, TRUE),
(20, 10, 1, 25.00, 4.50, 0.00, 29.50, 'CREDIT_CARD', '2024-07-15 09:00:00', NULL, NULL, TRUE),
-- Prepaid packages (returns)
(21, 1, 1, 25.00, 5.00, 0.00, 30.00, 'PREPAID', '2024-11-15 08:00:00', NULL, NULL, TRUE),
(22, 2, 2, 15.00, 7.88, 0.00, 22.88, 'PREPAID', '2024-11-15 09:00:00', NULL, NULL, TRUE),
(23, 3, 1, 25.00, 1.00, 0.00, 26.00, 'PREPAID', '2024-11-15 10:00:00', NULL, NULL, TRUE);




