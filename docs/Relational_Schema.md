# Relational Schema Documentation
## Package Delivery Company Database

### Schema Design Principles
The relational schema was derived from the E-R diagram and refined using normalization principles (3NF). All tables are in at least Third Normal Form (3NF).

### Table Descriptions

#### 1. Customer
```sql
Customer(customer_id, first_name, last_name, email, phone, customer_type, 
         account_number, credit_card_number, created_date)
```
- **Primary Key:** customer_id
- **Functional Dependencies:**
  - customer_id → all attributes
  - email → customer_id (unique)
  - account_number → customer_id (unique, for contract customers)
- **Normalization:** 3NF (no transitive dependencies)

#### 2. Address
```sql
Address(address_id, customer_id, street_address, city, state, zip_code, 
        country, address_type, is_primary)
```
- **Primary Key:** address_id
- **Foreign Key:** customer_id → Customer(customer_id)
- **Functional Dependencies:**
  - address_id → all attributes
  - (customer_id, street_address, city, state, zip_code) → address_id (composite key candidate)
- **Normalization:** 3NF

#### 3. Recipient
```sql
Recipient(recipient_id, first_name, last_name, email, phone, address_id)
```
- **Primary Key:** recipient_id
- **Foreign Key:** address_id → Address(address_id)
- **Normalization:** 3NF

#### 4. ServiceType
```sql
ServiceType(service_id, service_name, delivery_days, base_price, 
            price_per_kg, description)
```
- **Primary Key:** service_id
- **Unique:** service_name
- **Normalization:** 3NF

#### 5. PackageType
```sql
PackageType(package_type_id, type_name, max_weight_kg, max_dimensions, base_price)
```
- **Primary Key:** package_type_id
- **Unique:** type_name
- **Normalization:** 3NF

#### 6. Package
```sql
Package(package_id, tracking_number, customer_id, recipient_id, service_id, 
        package_type_id, weight_kg, declared_value, contents_description, 
        is_hazardous, is_international, customs_declaration, created_date, 
        promised_delivery_date, actual_delivery_date, status)
```
- **Primary Key:** package_id
- **Unique:** tracking_number
- **Foreign Keys:**
  - customer_id → Customer(customer_id)
  - recipient_id → Recipient(recipient_id)
  - service_id → ServiceType(service_id)
  - package_type_id → PackageType(package_type_id)
- **Normalization:** 3NF

#### 7. Warehouse
```sql
Warehouse(warehouse_id, warehouse_code, name, address_id, capacity)
```
- **Primary Key:** warehouse_id
- **Unique:** warehouse_code
- **Foreign Key:** address_id → Address(address_id)
- **Normalization:** 3NF

#### 8. Truck
```sql
Truck(truck_id, truck_number, license_plate, capacity_kg, 
        current_warehouse_id, is_active)
```
- **Primary Key:** truck_id
- **Unique:** truck_number, license_plate
- **Foreign Key:** current_warehouse_id → Warehouse(warehouse_id)
- **Normalization:** 3NF

#### 9. Employee
```sql
Employee(employee_id, first_name, last_name, email, phone, employee_type, hire_date)
```
- **Primary Key:** employee_id
- **Unique:** email
- **Normalization:** 3NF

#### 10. PackageTracking
```sql
PackageTracking(tracking_id, package_id, location_type, warehouse_id, 
                truck_id, status, timestamp, notes)
```
- **Primary Key:** tracking_id
- **Foreign Keys:**
  - package_id → Package(package_id)
  - warehouse_id → Warehouse(warehouse_id) [nullable]
  - truck_id → Truck(truck_id) [nullable]
- **Normalization:** 3NF
- **Note:** This table implements a time-series tracking system, allowing historical queries

#### 11. TruckAssignment
```sql
TruckAssignment(assignment_id, truck_id, employee_id, assignment_date, 
                end_date, is_active)
```
- **Primary Key:** assignment_id
- **Foreign Keys:**
  - truck_id → Truck(truck_id)
  - employee_id → Employee(employee_id)
- **Normalization:** 3NF
- **Note:** Tracks assignment history (many-to-many relationship with temporal aspect)

#### 12. Shipment
```sql
Shipment(shipment_id, package_id, truck_id, warehouse_id, pickup_date, 
         delivery_date, delivery_signature, delivery_notes)
```
- **Primary Key:** shipment_id
- **Foreign Keys:**
  - package_id → Package(package_id)
  - truck_id → Truck(truck_id) [nullable]
  - warehouse_id → Warehouse(warehouse_id) [nullable]
- **Normalization:** 3NF

#### 13. Billing
```sql
Billing(billing_id, package_id, customer_id, service_id, base_charge, 
        weight_charge, additional_charges, total_charge, payment_method, 
        payment_date, billing_month, billing_year, is_paid)
```
- **Primary Key:** billing_id
- **Foreign Keys:**
  - package_id → Package(package_id)
  - customer_id → Customer(customer_id)
  - service_id → ServiceType(service_id)
- **Normalization:** 3NF
- **Note:** Separated from Package to support different billing cycles and payment methods

### Indexes

#### Primary Indexes
- All primary keys are automatically indexed

#### Secondary Indexes
- **Customer:** customer_type, account_number
- **Address:** zip_code, street_address (prefix index)
- **Package:** tracking_number, status, promised_delivery_date, created_date
- **PackageTracking:** (package_id, timestamp), (truck_id, timestamp), (warehouse_id, timestamp)
- **Truck:** truck_number
- **Warehouse:** warehouse_code
- **Billing:** (customer_id, billing_month, billing_year), is_paid, payment_date
- **TruckAssignment:** (truck_id, is_active), (employee_id, is_active)

### Constraints

#### Referential Integrity
- All foreign keys have appropriate ON DELETE actions:
  - CASCADE: For dependent records (e.g., Address when Customer is deleted)
  - RESTRICT: For critical relationships (e.g., Package cannot be deleted if Billing exists)
  - SET NULL: For optional relationships (e.g., Truck.current_warehouse_id)

#### Check Constraints
- delivery_days > 0 (enforced at application level)
- weight_kg > 0 (enforced at application level)
- total_charge = base_charge + weight_charge + additional_charges (enforced at application level)
- billing_month BETWEEN 1 AND 12 (enforced at application level)

### Normalization Analysis

#### First Normal Form (1NF)
- All tables have atomic values
- No repeating groups
- ✓ All tables satisfy 1NF

#### Second Normal Form (2NF)
- All non-key attributes are fully functionally dependent on the primary key
- No partial dependencies
- ✓ All tables satisfy 2NF

#### Third Normal Form (3NF)
- No transitive dependencies
- All non-key attributes are non-transitively dependent on the primary key
- ✓ All tables satisfy 3NF

### Design Rationale

1. **Separation of Concerns:**
   - Billing separated from Package to support different payment methods and billing cycles
   - Address separated from Customer to support multiple addresses per customer
   - PackageTracking separated from Package to maintain historical records

2. **Temporal Data Handling:**
   - PackageTracking table allows querying package location at any point in time
   - TruckAssignment table tracks assignment history

3. **Flexibility:**
   - Support for both contract and one-time customers
   - Support for different payment methods (account, credit card, prepaid)
   - Support for international shipments with customs declarations
   - Support for hazardous materials tracking

4. **Performance Optimization:**
   - Strategic indexes on frequently queried columns
   - Composite indexes for common query patterns (e.g., customer billing queries)

### Potential Enhancements
1. **Boyce-Codd Normal Form (BCNF):** Current design is already in BCNF
2. **Fourth Normal Form (4NF):** No multi-valued dependencies present
3. **Denormalization Considerations:** Could denormalize for read-heavy workloads, but current design prioritizes data integrity




