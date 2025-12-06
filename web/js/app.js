// Package Delivery Company - Frontend JavaScript
// This is a simplified version - in production, this would connect to a backend API

// Navigation handling
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        const targetId = link.getAttribute('href').substring(1);
        
        // Update active nav link
        document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
        link.classList.add('active');
        
        // Show target section
        document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
        document.getElementById(targetId).classList.add('active');
    });
});

// Track Package Function
function trackPackage() {
    const trackingNumber = document.getElementById('tracking-number').value;
    const resultsDiv = document.getElementById('tracking-results');
    
    if (!trackingNumber) {
        resultsDiv.innerHTML = '<div class="error">Please enter a tracking number.</div>';
        return;
    }
    
    // Simulated API call - in production, this would be a real API endpoint
    resultsDiv.innerHTML = '<p>Loading tracking information...</p>';
    
    // Simulate API response
    setTimeout(() => {
        // This is a placeholder - in production, use fetch() to call backend
        resultsDiv.innerHTML = `
            <h3>Tracking Information for ${trackingNumber}</h3>
            <div class="success">
                <p><strong>Status:</strong> <span class="status-badge status-in-transit">IN TRANSIT</span></p>
                <p><strong>Created:</strong> 2024-11-01 08:00:00</p>
                <p><strong>Promised Delivery:</strong> 2024-11-02 17:00:00</p>
                <p><strong>Current Location:</strong> Out for delivery on Truck 1721</p>
                <p><strong>Last Update:</strong> 2024-11-02 08:00:00 - Out for delivery</p>
            </div>
            <p><em>Note: This is a demo. In production, this would connect to the database via backend API.</em></p>
        `;
    }, 500);
}

// Create Shipment Function
function createShipment(event) {
    event.preventDefault();
    const resultsDiv = document.getElementById('shipment-results');
    
    // Collect form data
    const formData = {
        customer_id: document.getElementById('customer-id').value,
        recipient_id: document.getElementById('recipient-id').value,
        service_id: document.getElementById('service-type').value,
        package_type_id: document.getElementById('package-type').value,
        weight_kg: document.getElementById('weight').value,
        declared_value: document.getElementById('declared-value').value,
        contents: document.getElementById('contents').value,
        is_hazardous: document.getElementById('is-hazardous').checked,
        is_international: document.getElementById('is-international').checked
    };
    
    // Simulate API call
    resultsDiv.innerHTML = '<p>Creating shipment...</p>';
    
    setTimeout(() => {
        const trackingNumber = 'TRK-' + new Date().getFullYear() + '-' + 
                              String(Math.floor(Math.random() * 1000)).padStart(3, '0');
        resultsDiv.innerHTML = `
            <div class="success">
                <h3>Shipment Created Successfully!</h3>
                <p><strong>Tracking Number:</strong> ${trackingNumber}</p>
                <p><strong>Status:</strong> <span class="status-badge status-pending">PENDING</span></p>
                <p>Your package will be picked up soon.</p>
            </div>
            <p><em>Note: This is a demo. In production, this would insert into the database via backend API.</em></p>
        `;
        document.getElementById('shipment-form').reset();
    }, 500);
}

// View Billing Function
function viewBilling() {
    const customerId = document.getElementById('billing-customer-id').value;
    const month = document.getElementById('billing-month').value;
    const year = document.getElementById('billing-year').value;
    const resultsDiv = document.getElementById('billing-results');
    
    if (!customerId) {
        resultsDiv.innerHTML = '<div class="error">Please enter a customer ID.</div>';
        return;
    }
    
    resultsDiv.innerHTML = '<p>Loading billing information...</p>';
    
    setTimeout(() => {
        resultsDiv.innerHTML = `
            <h3>Billing Statement for Customer ${customerId}</h3>
            <p><strong>Billing Period:</strong> ${month}/${year}</p>
            <table>
                <thead>
                    <tr>
                        <th>Tracking Number</th>
                        <th>Service</th>
                        <th>Date</th>
                        <th>Amount</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>TRK-2024-001</td>
                        <td>Overnight Express</td>
                        <td>2024-11-01</td>
                        <td>$31.25</td>
                        <td><span class="status-badge status-pending">Unpaid</span></td>
                    </tr>
                    <tr>
                        <td>TRK-2024-002</td>
                        <td>Second Day</td>
                        <td>2024-11-05</td>
                        <td>$23.75</td>
                        <td><span class="status-badge status-pending">Unpaid</span></td>
                    </tr>
                </tbody>
                <tfoot>
                    <tr>
                        <th colspan="3">Total Amount Owed:</th>
                        <th>$55.00</th>
                        <th></th>
                    </tr>
                </tfoot>
            </table>
            <p><em>Note: This is a demo. In production, this would query the database via backend API.</em></p>
        `;
    }, 500);
}

// Generate Report Function
function generateReport(reportType) {
    const resultsDiv = document.getElementById('report-results');
    resultsDiv.innerHTML = '<p>Generating report...</p>';
    
    setTimeout(() => {
        let content = '';
        
        switch(reportType) {
            case 'top-customers':
                content = `
                    <h3>Top Customers by Number of Packages (Past Year)</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Customer ID</th>
                                <th>Name</th>
                                <th>Total Packages</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>1</td>
                                <td>John Smith</td>
                                <td>15</td>
                            </tr>
                            <tr>
                                <td>2</td>
                                <td>Sarah Johnson</td>
                                <td>12</td>
                            </tr>
                            <tr>
                                <td>3</td>
                                <td>Michael Brown</td>
                                <td>10</td>
                            </tr>
                        </tbody>
                    </table>
                `;
                break;
            case 'top-spenders':
                content = `
                    <h3>Top Customers by Spending (Past Year)</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Customer ID</th>
                                <th>Name</th>
                                <th>Total Spent</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>1</td>
                                <td>John Smith</td>
                                <td>$450.00</td>
                            </tr>
                            <tr>
                                <td>2</td>
                                <td>Sarah Johnson</td>
                                <td>$380.00</td>
                            </tr>
                            <tr>
                                <td>5</td>
                                <td>David Wilson</td>
                                <td>$320.00</td>
                            </tr>
                        </tbody>
                    </table>
                `;
                break;
            case 'late-deliveries':
                content = `
                    <h3>Packages Not Delivered Within Promised Time</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Tracking Number</th>
                                <th>Customer</th>
                                <th>Promised Date</th>
                                <th>Actual Date</th>
                                <th>Hours Late</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>TRK-2024-024</td>
                                <td>Emily Davis</td>
                                <td>2024-10-03</td>
                                <td>2024-10-04</td>
                                <td>17</td>
                            </tr>
                            <tr>
                                <td>TRK-2024-025</td>
                                <td>David Wilson</td>
                                <td>2024-09-12</td>
                                <td>2024-09-14</td>
                                <td>42</td>
                            </tr>
                        </tbody>
                    </table>
                `;
                break;
            case 'street-customers':
                content = `
                    <h3>Street with Most Customers</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Street Address</th>
                                <th>City</th>
                                <th>State</th>
                                <th>Customer Count</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>123 Main Street</td>
                                <td>New York</td>
                                <td>NY</td>
                                <td>3</td>
                            </tr>
                        </tbody>
                    </table>
                `;
                break;
        }
        
        resultsDiv.innerHTML = content + '<p><em>Note: This is a demo. In production, this would query the database via backend API.</em></p>';
    }, 500);
}




