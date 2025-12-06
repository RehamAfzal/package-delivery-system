# E-R Diagram Documentation
## Package Delivery Company Database

### Entity Sets

#### 1. **Customer**
- **Attributes:**
  - customer_id (Primary Key)
  - first_name
  - last_name
  - email (Unique)
  - phone
  - customer_type (CONTRACT or ONETIME)
  - account_number (Unique, for contract customers)
  - credit_card_number (for one-time customers)
  - created_date

#### 2. **Address**
- **Attributes:**
  - address_id (Primary Key)
  - customer_id (Foreign Key → Customer)
  - street_address
  - city
  - state
  - zip_code
  - country
  - address_type (SHIPPING, BILLING, or BOTH)
  - is_primary

#### 3. **Recipient**
- **Attributes:**
  - recipient_id (Primary Key)
  - first_name
  - last_name
  - email
  - phone
  - address_id (Foreign Key → Address)

#### 4. **ServiceType**
- **Attributes:**
  - service_id (Primary Key)
  - service_name (Unique)
  - delivery_days
  - base_price
  - price_per_kg
  - description

#### 5. **PackageType**
- **Attributes:**
  - package_type_id (Primary Key)
  - type_name (Unique)
  - max_weight_kg
  - max_dimensions
  - base_price

#### 6. **Package**
- **Attributes:**
  - package_id (Primary Key)
  - tracking_number (Unique)
  - customer_id (Foreign Key → Customer)
  - recipient_id (Foreign Key → Recipient)
  - service_id (Foreign Key → ServiceType)
  - package_type_id (Foreign Key → PackageType)
  - weight_kg
  - declared_value
  - contents_description
  - is_hazardous
  - is_international
  - customs_declaration
  - created_date
  - promised_delivery_date
  - actual_delivery_date
  - status (PENDING, IN_TRANSIT, OUT_FOR_DELIVERY, DELIVERED, EXCEPTION)

#### 7. **Warehouse**
- **Attributes:**
  - warehouse_id (Primary Key)
  - warehouse_code (Unique)
  - name
  - address_id (Foreign Key → Address)
  - capacity

#### 8. **Truck**
- **Attributes:**
  - truck_id (Primary Key)
  - truck_number (Unique)
  - license_plate (Unique)
  - capacity_kg
  - current_warehouse_id (Foreign Key → Warehouse)
  - is_active

#### 9. **Employee**
- **Attributes:**
  - employee_id (Primary Key)
  - first_name
  - last_name
  - email (Unique)
  - phone
  - employee_type (DRIVER, WAREHOUSE_STAFF, MANAGER, ADMIN)
  - hire_date

### Relationship Sets

#### 1. **Customer-Address** (One-to-Many)
- A customer can have multiple addresses
- An address belongs to one customer
- Cardinality: 1:N

#### 2. **Address-Recipient** (One-to-Many)
- An address can have multiple recipients
- A recipient has one address
- Cardinality: 1:N

#### 3. **Customer-Package** (One-to-Many)
- A customer can ship multiple packages
- A package is shipped by one customer
- Cardinality: 1:N

#### 4. **Recipient-Package** (One-to-Many)
- A recipient can receive multiple packages
- A package is delivered to one recipient
- Cardinality: 1:N

#### 5. **ServiceType-Package** (One-to-Many)
- A service type can be used for multiple packages
- A package uses one service type
- Cardinality: 1:N

#### 6. **PackageType-Package** (One-to-Many)
- A package type can be used for multiple packages
- A package has one package type
- Cardinality: 1:N

#### 7. **Package-PackageTracking** (One-to-Many)
- A package can have multiple tracking records
- A tracking record belongs to one package
- Cardinality: 1:N
- **Attributes:**
  - location_type (WAREHOUSE, TRUCK, IN_TRANSIT)
  - warehouse_id (Foreign Key → Warehouse, optional)
  - truck_id (Foreign Key → Truck, optional)
  - status
  - timestamp
  - notes

#### 8. **Warehouse-PackageTracking** (One-to-Many)
- A warehouse can have multiple tracking records
- A tracking record can reference one warehouse
- Cardinality: 1:N (optional)

#### 9. **Truck-PackageTracking** (One-to-Many)
- A truck can have multiple tracking records
- A tracking record can reference one truck
- Cardinality: 1:N (optional)

#### 10. **Truck-Warehouse** (Many-to-One)
- A truck can be at one warehouse
- A warehouse can have multiple trucks
- Cardinality: N:1

#### 11. **Truck-TruckAssignment** (One-to-Many)
- A truck can have multiple assignments
- An assignment is for one truck
- Cardinality: 1:N

#### 12. **Employee-TruckAssignment** (One-to-Many)
- An employee can have multiple truck assignments
- An assignment is for one employee
- Cardinality: 1:N

#### 13. **Package-Shipment** (One-to-One)
- A package can have one shipment record
- A shipment record is for one package
- Cardinality: 1:1
- **Attributes:**
  - truck_id (Foreign Key → Truck, optional)
  - warehouse_id (Foreign Key → Warehouse, optional)
  - pickup_date
  - delivery_date
  - delivery_signature
  - delivery_notes

#### 14. **Package-Billing** (One-to-One)
- A package has one billing record
- A billing record is for one package
- Cardinality: 1:1
- **Attributes:**
  - customer_id (Foreign Key → Customer)
  - service_id (Foreign Key → ServiceType)
  - base_charge
  - weight_charge
  - additional_charges
  - total_charge
  - payment_method (ACCOUNT, CREDIT_CARD, PREPAID)
  - payment_date
  - billing_month
  - billing_year
  - is_paid

### Key Constraints
- **Primary Keys:** All entity sets have a primary key (ID field)
- **Unique Constraints:** 
  - Customer.email, Customer.account_number
  - Package.tracking_number
  - Truck.truck_number, Truck.license_plate
  - Warehouse.warehouse_code
  - ServiceType.service_name
  - PackageType.type_name
  - Employee.email

### Participation Constraints
- **Total Participation:**
  - Package must have a Customer (shipper)
  - Package must have a Recipient
  - Package must have a ServiceType
  - Package must have a PackageType
  - Address must belong to a Customer
  - Recipient must have an Address

- **Partial Participation:**
  - Customer may not have packages yet
  - Truck may not be assigned to a warehouse
  - Package may not have tracking records yet (though in practice it should)

### Notes on Design Decisions
1. **Address as separate entity:** Allows customers to have multiple addresses (shipping, billing, etc.)
2. **Recipient as separate entity:** Recipients may not be customers (e.g., gift shipments)
3. **PackageTracking table:** Tracks historical location and status changes, enabling time-based queries
4. **Billing table:** Separates billing information from package information for better normalization
5. **Shipment table:** Links packages to physical transportation (trucks, warehouses)
6. **TruckAssignment table:** Tracks which employees (drivers) are assigned to which trucks over time




