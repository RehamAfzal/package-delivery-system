# Setup Guide - Package Delivery Company Database System

## Quick Start

### Step 1: Install MySQL
1. Download and install MySQL 8.0+ from https://dev.mysql.com/downloads/
2. During installation, set a root password
3. Verify installation: `mysql --version`

### Step 2: Create Database
```bash
# Login to MySQL
mysql -u root -p

# Create database and users (schema.sql does this automatically)
mysql -u root -p < database/schema.sql
```

### Step 3: Populate Data
```bash
mysql -u root -p package_delivery < database/data.sql
```

### Step 4: Install Python Dependencies
```bash
cd src/python
pip install -r requirements.txt
```

### Step 5: Run Web Application
```bash
cd src/python
python app.py
```

Open browser: http://localhost:5000

## Detailed Setup

### Database Configuration

The schema.sql file creates:
- Database: `package_delivery`
- DBA User: `dba_user` / `dba_password_2025`
- App User: `app_user` / `app_password_2025`

**Important:** Change these passwords in production!

### Verifying Installation

1. **Check database exists:**
   ```sql
   SHOW DATABASES;
   USE package_delivery;
   SHOW TABLES;
   ```

2. **Check data population:**
   ```sql
   SELECT COUNT(*) FROM Customer;
   SELECT COUNT(*) FROM Package;
   SELECT COUNT(*) FROM Billing;
   ```

3. **Test a query:**
   ```sql
   SELECT * FROM Package LIMIT 5;
   ```

### Troubleshooting

**Issue: Cannot connect to MySQL**
- Ensure MySQL service is running
- Check username/password
- Verify MySQL is listening on localhost:3306

**Issue: Permission denied**
- Use root user for initial setup
- Or grant privileges: `GRANT ALL ON package_delivery.* TO 'your_user'@'localhost';`

**Issue: Foreign key constraint fails**
- Ensure schema.sql ran completely
- Check that all tables were created
- Verify data.sql inserts data in correct order

**Issue: Python cannot connect**
- Verify MySQL credentials in app.py
- Ensure mysql-connector-python is installed
- Check MySQL user has proper permissions

## Testing Queries

All required queries are in `database/queries.sql`. To test:

```bash
# Run all queries
mysql -u root -p package_delivery < database/queries.sql

# Or run interactively
mysql -u root -p package_delivery
source database/queries.sql;
```

## Project Structure

```
package-delivery-system/
├── README.md              # Main documentation
├── SETUP.md              # This file
├── database/
│   ├── schema.sql        # Database schema (run first)
│   ├── data.sql          # Sample data (run second)
│   └── queries.sql       # Required queries
├── docs/
│   ├── ER_Diagram.md     # E-R diagram documentation
│   ├── Relational_Schema.md # Relational schema docs
│   └── Project_Report.md # Project report template
├── src/
│   └── python/
│       ├── app.py        # Flask web application
│       ├── cli_interface.py # Command-line interface
│       └── requirements.txt # Python dependencies
└── web/
    ├── index.html        # Web interface
    ├── css/
    │   └── style.css     # Styles
    └── js/
        └── app.js        # Frontend JavaScript
```

## Next Steps

1. Review the E-R diagram in `docs/ER_Diagram.md`
2. Study the relational schema in `docs/Relational_Schema.md`
3. Run the queries in `database/queries.sql`
4. Test the web interface
5. Customize for your needs

## Support

For issues or questions:
1. Check MySQL error logs
2. Verify all prerequisites are installed
3. Review the documentation files
4. Check that all SQL scripts ran successfully




