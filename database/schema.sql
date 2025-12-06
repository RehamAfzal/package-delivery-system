-- Package Delivery Company Database Schema
-- CSC 411/511 Course Project
-- Created: 2025

DROP DATABASE IF EXISTS package_delivery;
CREATE DATABASE package_delivery;
USE package_delivery;

-- ============================================
-- ENTITY TABLES
-- ============================================

-- Customer Table
-- Supports both contract customers (monthly billing) and one-time customers
CREATE TABLE Customer (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    customer_type ENUM('CONTRACT', 'ONETIME') NOT NULL,
    account_number VARCHAR(20) UNIQUE,  -- For contract customers
    credit_card_number VARCHAR(20),     -- For one-time customers
    created_date DATE NOT NULL,
    INDEX idx_customer_type (customer_type),
    INDEX idx_account_number (account_number)
);

-- Address Table
-- Separate table to handle multiple addresses per customer
CREATE TABLE Address (
    address_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    street_address VARCHAR(200) NOT NULL,
    city VARCHAR(50) NOT NULL,
    state VARCHAR(50) NOT NULL,
    zip_code VARCHAR(10) NOT NULL,
    country VARCHAR(50) DEFAULT 'USA',
    address_type ENUM('SHIPPING', 'BILLING', 'BOTH') DEFAULT 'BOTH',
    is_primary BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id) ON DELETE CASCADE,
    INDEX idx_zip_code (zip_code),
    INDEX idx_street (street_address(50))
);

-- Recipient Table
-- People who receive packages (may or may not be customers)
CREATE TABLE Recipient (
    recipient_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20),
    address_id INT NOT NULL,
    FOREIGN KEY (address_id) REFERENCES Address(address_id) ON DELETE RESTRICT
);

-- Service Type Table
-- Different service levels (overnight, second-day, standard, etc.)
CREATE TABLE ServiceType (
    service_id INT PRIMARY KEY AUTO_INCREMENT,
    service_name VARCHAR(50) NOT NULL UNIQUE,
    delivery_days INT NOT NULL,  -- Expected delivery time in days
    base_price DECIMAL(10, 2) NOT NULL,
    price_per_kg DECIMAL(10, 2) NOT NULL,
    description TEXT
);

-- Package Type Table
-- Different package types (envelope, small box, large box, etc.)
CREATE TABLE PackageType (
    package_type_id INT PRIMARY KEY AUTO_INCREMENT,
    type_name VARCHAR(50) NOT NULL UNIQUE,
    max_weight_kg DECIMAL(8, 2),
    max_dimensions VARCHAR(50),
    base_price DECIMAL(10, 2)
);

-- Package Table
-- Core entity for tracking packages
CREATE TABLE Package (
    package_id INT PRIMARY KEY AUTO_INCREMENT,
    tracking_number VARCHAR(20) UNIQUE NOT NULL,
    customer_id INT NOT NULL,
    recipient_id INT NOT NULL,
    service_id INT NOT NULL,
    package_type_id INT NOT NULL,
    weight_kg DECIMAL(8, 2) NOT NULL,
    declared_value DECIMAL(10, 2),
    contents_description TEXT,
    is_hazardous BOOLEAN DEFAULT FALSE,
    is_international BOOLEAN DEFAULT FALSE,
    customs_declaration TEXT,  -- For international shipments
    created_date DATETIME NOT NULL,
    promised_delivery_date DATETIME,
    actual_delivery_date DATETIME,
    status ENUM('PENDING', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'DELIVERED', 'EXCEPTION') DEFAULT 'PENDING',
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id) ON DELETE RESTRICT,
    FOREIGN KEY (recipient_id) REFERENCES Recipient(recipient_id) ON DELETE RESTRICT,
    FOREIGN KEY (service_id) REFERENCES ServiceType(service_id) ON DELETE RESTRICT,
    FOREIGN KEY (package_type_id) REFERENCES PackageType(package_type_id) ON DELETE RESTRICT,
    INDEX idx_tracking_number (tracking_number),
    INDEX idx_status (status),
    INDEX idx_delivery_date (promised_delivery_date),
    INDEX idx_created_date (created_date)
);

-- Warehouse Table
-- Distribution centers and warehouses
CREATE TABLE Warehouse (
    warehouse_id INT PRIMARY KEY AUTO_INCREMENT,
    warehouse_code VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    address_id INT NOT NULL,
    capacity INT,  -- Maximum packages
    FOREIGN KEY (address_id) REFERENCES Address(address_id) ON DELETE RESTRICT,
    INDEX idx_warehouse_code (warehouse_code)
);

-- Truck Table
-- Delivery trucks
CREATE TABLE Truck (
    truck_id INT PRIMARY KEY AUTO_INCREMENT,
    truck_number VARCHAR(20) UNIQUE NOT NULL,
    license_plate VARCHAR(20) UNIQUE NOT NULL,
    capacity_kg DECIMAL(8, 2),
    current_warehouse_id INT,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (current_warehouse_id) REFERENCES Warehouse(warehouse_id) ON DELETE SET NULL,
    INDEX idx_truck_number (truck_number)
);

-- Employee Table
-- Company employees (drivers, warehouse staff, etc.)
CREATE TABLE Employee (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    employee_type ENUM('DRIVER', 'WAREHOUSE_STAFF', 'MANAGER', 'ADMIN') NOT NULL,
    hire_date DATE NOT NULL,
    INDEX idx_employee_type (employee_type)
);

-- ============================================
-- RELATIONSHIP TABLES
-- ============================================

-- Package Tracking Table
-- Tracks package location and status changes over time
CREATE TABLE PackageTracking (
    tracking_id INT PRIMARY KEY AUTO_INCREMENT,
    package_id INT NOT NULL,
    location_type ENUM('WAREHOUSE', 'TRUCK', 'IN_TRANSIT') NOT NULL,
    warehouse_id INT,
    truck_id INT,
    status ENUM('PENDING', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'DELIVERED', 'EXCEPTION') NOT NULL,
    timestamp DATETIME NOT NULL,
    notes TEXT,
    FOREIGN KEY (package_id) REFERENCES Package(package_id) ON DELETE CASCADE,
    FOREIGN KEY (warehouse_id) REFERENCES Warehouse(warehouse_id) ON DELETE SET NULL,
    FOREIGN KEY (truck_id) REFERENCES Truck(truck_id) ON DELETE SET NULL,
    INDEX idx_package_timestamp (package_id, timestamp),
    INDEX idx_truck_timestamp (truck_id, timestamp),
    INDEX idx_warehouse_timestamp (warehouse_id, timestamp)
);

-- Truck Assignment Table
-- Assigns employees (drivers) to trucks
CREATE TABLE TruckAssignment (
    assignment_id INT PRIMARY KEY AUTO_INCREMENT,
    truck_id INT NOT NULL,
    employee_id INT NOT NULL,
    assignment_date DATE NOT NULL,
    end_date DATE,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (truck_id) REFERENCES Truck(truck_id) ON DELETE CASCADE,
    FOREIGN KEY (employee_id) REFERENCES Employee(employee_id) ON DELETE CASCADE,
    INDEX idx_truck_active (truck_id, is_active),
    INDEX idx_employee_active (employee_id, is_active)
);

-- Shipment Table
-- Links packages to shipments (a shipment can contain multiple packages)
CREATE TABLE Shipment (
    shipment_id INT PRIMARY KEY AUTO_INCREMENT,
    package_id INT NOT NULL,
    truck_id INT,
    warehouse_id INT,
    pickup_date DATETIME,
    delivery_date DATETIME,
    delivery_signature VARCHAR(100),  -- Recipient signature
    delivery_notes TEXT,
    FOREIGN KEY (package_id) REFERENCES Package(package_id) ON DELETE CASCADE,
    FOREIGN KEY (truck_id) REFERENCES Truck(truck_id) ON DELETE SET NULL,
    FOREIGN KEY (warehouse_id) REFERENCES Warehouse(warehouse_id) ON DELETE SET NULL,
    INDEX idx_pickup_date (pickup_date),
    INDEX idx_delivery_date (delivery_date)
);

-- Billing Table
-- Tracks charges for packages
CREATE TABLE Billing (
    billing_id INT PRIMARY KEY AUTO_INCREMENT,
    package_id INT NOT NULL,
    customer_id INT NOT NULL,
    service_id INT NOT NULL,
    base_charge DECIMAL(10, 2) NOT NULL,
    weight_charge DECIMAL(10, 2) NOT NULL,
    additional_charges DECIMAL(10, 2) DEFAULT 0.00,
    total_charge DECIMAL(10, 2) NOT NULL,
    payment_method ENUM('ACCOUNT', 'CREDIT_CARD', 'PREPAID') NOT NULL,
    payment_date DATETIME,
    billing_month INT,  -- For monthly billing (1-12)
    billing_year INT,   -- For monthly billing
    is_paid BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (package_id) REFERENCES Package(package_id) ON DELETE RESTRICT,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id) ON DELETE RESTRICT,
    FOREIGN KEY (service_id) REFERENCES ServiceType(service_id) ON DELETE RESTRICT,
    INDEX idx_customer_billing (customer_id, billing_month, billing_year),
    INDEX idx_payment_status (is_paid),
    INDEX idx_payment_date (payment_date)
);

-- ============================================
-- CREATE DBA USER
-- ============================================
CREATE USER IF NOT EXISTS 'dba_user'@'localhost' IDENTIFIED BY 'dba_password_2025';
GRANT ALL PRIVILEGES ON package_delivery.* TO 'dba_user'@'localhost';

-- ============================================
-- CREATE APPLICATION USER
-- ============================================
CREATE USER IF NOT EXISTS 'app_user'@'localhost' IDENTIFIED BY 'app_password_2025';
GRANT SELECT, INSERT, UPDATE ON package_delivery.* TO 'app_user'@'localhost';

FLUSH PRIVILEGES;




