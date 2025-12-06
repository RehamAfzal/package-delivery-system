# Package Delivery Company Database System

## Project Overview
This project is a database system for a package delivery company, similar to FedEx or UPS. It tracks packages, customers, shipments, billing, and delivery status.

## Project Structure
```
package-delivery-system/
├── README.txt                 # This file
├── FILES_CREATED.txt         # Documentation of all files created
├── database/
│   ├── schema.sql           # Database schema (DDL)
│   ├── data.sql             # Sample data (DML)
│   └── queries.sql          # Required queries
├── docs/
│   ├── ER_Diagram.md        # E-R diagram description
│   ├── Relational_Schema.md # Relational schema documentation
│   └── Project_Report.md   # Final project report
├── src/
│   ├── java/                # Java application code (if using Java)
│   └── python/              # Python application code
│       ├── app.py           # Main Flask web application
│       ├── cli_interface.py # Command-line interface
│       ├── create_2025_package.py # Script to create test packages
│       ├── get_ids.py       # Script to view available IDs
│       ├── insert_test_data.py # Script to insert test data
│       ├── run_all_queries.py # Script to run all required queries
│       ├── test_concurrency.py # Concurrency testing script
│       ├── requirements.txt # Python dependencies
│       └── templates/       # HTML templates
│           ├── base.html    # Base template with navigation
│           ├── index.html # Package tracking page
│           ├── create_shipment.html # Create shipment page
│           ├── billing.html # Billing page
│           ├── reports.html # Reports page
│           └── queries.html # Required queries testing page
├── web/
│   ├── index.html           # Main web interface
│   ├── css/                 # Stylesheets
│   ├── js/                  # JavaScript files
│   └── php/                 # PHP backend (if using PHP)
└── results/                 # Screenshots and query results
```

## Software Requirements
- **DBMS**: MySQL 8.0+ (preferred) or PostgreSQL
- **Programming Language**: Python 3.8+
- **Web Framework**: Flask
- **Web Technologies**: HTML5, CSS3, JavaScript
- **Python Packages**: flask, mysql-connector-python

## Database Setup Instructions

### Prerequisites
- MySQL 8.0+ installed and running
- Python 3.8+ (for web application)
- pip (Python package manager)

### 1. Create Database and Run Schema
```bash
# Option 1: Using MySQL command line
mysql -u root -p < database/schema.sql

# Option 2: Using MySQL Workbench or phpMyAdmin
# Open database/schema.sql and execute it
```

### 2. Populate Database with Sample Data
```bash
mysql -u root -p package_delivery < database/data.sql
```

Alternatively, you can use the Python scripts:
```bash
cd src/python
python insert_test_data.py
python create_2025_package.py
```

### 3. Verify Data Population
```bash
mysql -u root -p package_delivery -e "SELECT COUNT(*) FROM Customer; SELECT COUNT(*) FROM Package;"
```

### 4. Test Queries
```bash
# Run all queries using Python script
cd src/python
python run_all_queries.py

# Or run individual queries in MySQL client
mysql -u root -p package_delivery
```

## Running the Application

### Web Interface (Python Flask)

1. **Install Python Dependencies:**
   ```bash
   cd src/python
   pip install -r requirements.txt
   ```
   
   Required packages:
   - flask
   - mysql-connector-python

2. **Update Database Configuration:**
   Edit `src/python/app.py` and update the `DB_CONFIG` dictionary with your MySQL credentials:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'database': 'package_delivery',
       'user': 'app_user',
       'password': 'app_password_2025'
   }
   ```

3. **Run the Flask Application:**
   ```bash
   cd src/python
   python app.py
   ```

4. **Access the Web Interface:**
   - Open your browser and navigate to `http://localhost:5000` or `http://127.0.0.1:5000`
   - The interface provides:
     - **Track Package** (`/`): Track packages by tracking number
     - **Create Shipment** (`/create-shipment`): Create new shipments via web form
     - **Billing** (`/billing`): View customer billing information
     - **Reports** (`/reports`): View top customers and spending reports
     - **Queries** (`/queries`): Test all required database queries

### Command Line Interface (Python)

1. **Run the CLI:**
   ```bash
   cd src/python
   python cli_interface.py
   ```

2. **Follow the menu prompts** to:
   - Track packages
   - View customer bills
   - Generate reports

### Testing Scripts

1. **Run All Required Queries:**
   ```bash
   cd src/python
   python run_all_queries.py
   ```
   This script executes all required queries and displays results. Useful for generating screenshots.

2. **Test Concurrency:**
   ```bash
   cd src/python
   python test_concurrency.py
   ```
   This script tests the database's ability to handle multiple simultaneous operations.

3. **View Available IDs:**
   ```bash
   cd src/python
   python get_ids.py
   ```
   Displays available customer IDs, recipient IDs, service types, and package types for testing.

### Direct SQL Access

You can also access the database directly using MySQL:

```bash
mysql -u dba_user -p package_delivery
# Password: dba_password_2025
```

Then run queries from `database/queries.sql` or write your own.

## Database Accounts
- **DBA Account**: `dba_user` (password: see database setup)
- **Application Account**: `app_user` (password: see database setup)

## Key Features
- Package tracking from pickup to delivery with full history
- Customer management (contract and one-time customers)
- Billing system (monthly billing and credit card payments)
- Service type management (overnight, second-day, standard, international)
- Truck and warehouse tracking
- Delivery status and signature tracking
- International shipment handling with customs declarations
- Hazardous materials tracking
- Web interface with navigation
- API endpoints for all operations
- Works with multiple users at the same time

## API Endpoints

### Web Pages
- `GET /` - Track package page
- `GET /create-shipment` - Create shipment page
- `GET /billing` - Billing page
- `GET /reports` - Reports page
- `GET /queries` - Required queries testing page

### API Endpoints
- `GET /api/track/<tracking_number>` - Track a package
- `POST /api/shipment` - Create a new shipment
- `GET /api/billing/<customer_id>` - Get billing information
- `GET /api/billing/<customer_id>/simple` - Get simple bill (customer, address, amount)
- `GET /api/billing/<customer_id>/by-service` - Get bill grouped by service type
- `GET /api/reports/top-customers` - Get top customers by packages
- `GET /api/reports/top-spenders` - Get top customers by spending
- `GET /api/dropdown-data` - Get data for form dropdowns
- `GET /api/queries/truck-crash/<truck_number>` - Truck crash scenario query
- `GET /api/queries/street-most-customers` - Street with most customers
- `GET /api/queries/late-deliveries` - Packages not delivered on time

## Required Queries
All required queries are implemented and can be accessed via:

1. **Web Interface**: Navigate to `/queries` page
2. **Command Line**: Run `python run_all_queries.py`
3. **API Endpoints**: Use the `/api/queries/*` endpoints

The queries include:
1. Find customers/recipients with packages on crashed truck 1721
2. Find last successful delivery by truck 1721
3. Customer with most packages shipped in past year
4. Customer with highest spending in past year
5. Street with most customers
6. Packages not delivered within promised time
7. Generate monthly bills (simple, by service type, itemized)

## Testing

### Concurrency Testing
The system has been tested for concurrent operations using `test_concurrency.py`. The script tests:
- Multiple simultaneous shipment creations
- Concurrent package tracking operations
- Simultaneous billing queries
- Mixed operations

To run concurrency tests:
```bash
cd src/python
python test_concurrency.py
```

### Query Testing
All required queries can be tested through:
1. Web interface at `/queries`
2. Command-line script `run_all_queries.py`
3. Direct API calls

## File Descriptions

### Main Application Files
- `app.py` - Main Flask application with all routes and API endpoints
- `cli_interface.py` - Command-line interface for package tracking

### Utility Scripts
- `insert_test_data.py` - Inserts test data into the database
- `create_2025_package.py` - Creates test packages with 2025 tracking numbers
- `get_ids.py` - Displays available IDs for creating shipments
- `run_all_queries.py` - Runs all required queries and displays results
- `test_concurrency.py` - Tests database concurrency support

### Template Files
- `base.html` - Base template with navigation menu
- `index.html` - Package tracking interface
- `create_shipment.html` - Shipment creation form
- `billing.html` - Billing information display
- `reports.html` - Reports and analytics
- `queries.html` - Required queries testing interface

## Troubleshooting

### Database Connection Issues
- Verify MySQL is running: `mysql -u root -p`
- Check database exists: `SHOW DATABASES;`
- Verify user credentials in `app.py`

### Port Already in Use
If port 5000 is already in use, change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port number
```

### Missing Dependencies
Install all required packages:
```bash
pip install flask mysql-connector-python
```

## Author
[Your Name]

## Course Information
CSC 411/511 - Database Management Systems
Due Date: [Update with actual due date]

## Notes
- The web interface provides an elegant solution for all user types (customers, staff, marketing)
- All required queries are implemented and accessible via web interface
- Concurrency testing demonstrates the system can handle multiple simultaneous users
- The system supports both contract customers (monthly billing) and one-time customers (credit card)

