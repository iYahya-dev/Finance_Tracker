# Personal Finance Tracker

A full-stack web application for managing personal finances, tracking expenses, setting budgets, and visualizing spending patterns.

## Overview

Personal Finance Tracker is a Flask-based web application that helps users monitor their financial activities through an intuitive interface. The system supports expense tracking, income management, budget setting, and provides interactive data visualizations for monthly financial analysis.

## Features

### Core Functionality
- **Expense Management**: Add, view, and delete expense transactions with categorization
- **Income Tracking**: Record monthly income for accurate financial planning
- **Budget System**: Set spending limits per category and monitor adherence
- **Transaction History**: View all transactions filtered by month
- **Financial Dashboard**: Interactive monthly summary with income, expenses, and savings

### Data Visualization
- **Category Breakdown**: Doughnut chart showing expense distribution across categories
- **Income vs Expenses**: Bar chart comparing monthly income and expenditures
- **Budget Status**: Real-time monitoring of spending against set limits

## Tech Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML, CSS, JavaScript
- **UI Framework**: Bootstrap 5
- **Data Visualization**: Chart.js
- **Data Storage**: JSON file-based persistence
- **Templating**: Jinja2

## Project Structure

```
finance-tracker/
├── Finance_tracker.py          # Main Flask application
├── templates/                  # HTML templates
│   ├── index.html             # Home page
│   ├── add_expense.html       # Expense entry form
│   ├── transactions.html      # Transaction history
│   ├── dashboard.html         # Financial dashboard
│   ├── income.html            # Income management
│   ├── budget.html            # Budget setting
│   └── budget_status.html     # Budget monitoring
├── static/
│   └── style.css              # Custom styling
├── transactions.json          # Transaction data store
├── income.json                # Income records
└── budgets.json               # Budget limits
```

## Key Features Explained

### Transaction Management
- Automatic transaction ID generation (TX000001, TX000002, ...)
- Support for multiple expense categories
- Date-based filtering and search
- CRUD operations (Create, Read, Delete)

### Budget Monitoring
- Category-specific budget limits
- Month-wise budget tracking
- Status indicators (Over Budget, At Limit, Under Budget)
- Real-time spending calculations

### Financial Dashboard
- Monthly income, expenses, and savings summary
- Interactive Chart.js visualizations
- Category-wise spending analysis
- Responsive design for mobile and desktop

## Data Model

### Transaction
```json
{
  "tx_id": "TX000001",
  "date": "2026-04-15",
  "type": "EXPENSE",
  "category": "Food",
  "amount": 45.50,
  "note": "Grocery shopping"
}
```

### Income
```json
{
  "month": "2026-04",
  "amount": 3000.00
}
```

### Budget
```json
{
  "month": "2026-04",
  "category": "Food",
  "limit": 500.00
}
```

## Technical Implementation

### Backend Architecture
- **MVC Pattern**: Separation of data logic, business logic, and presentation
- **Form Validation**: Server-side input validation for all user inputs
- **Error Handling**: Try-catch blocks for file I/O operations
- **Session Management**: Flask flash messages for user feedback

### Frontend Features
- **Responsive Design**: Mobile-first approach with Bootstrap grid system
- **Interactive Charts**: Client-side rendering with Chart.js
- **Form Validation**: HTML5 validation with custom error messages
- **Dynamic Content**: Jinja2 templating for server-side rendering

### Data Persistence
- JSON file storage for lightweight data management
- Read-write operations with proper error handling
- Data integrity through validation functions
- Atomic file operations to prevent data corruption

## Usage Example

1. **Set Monthly Income**: Navigate to Income page, enter month (YYYY-MM) and amount
2. **Add Expenses**: Use Add Expense form to record transactions with date, category, and amount
3. **Set Budgets**: Define spending limits for each category
4. **View Dashboard**: Select a month to see financial summary and visualizations
5. **Monitor Budgets**: Check Budget Status to compare actual spending vs limits

## Input Validation

- **Date Format**: YYYY-MM-DD (e.g., 2026-04-15)
- **Month Format**: YYYY-MM (e.g., 2026-04)
- **Amount**: Positive numeric values
- **Category**: Non-empty string

## Future Enhancements

- Migrate from JSON to SQLite/PostgreSQL database
- Add user authentication and multi-user support
- Implement data export (CSV, PDF reports)
- Add recurring transactions feature
- Develop mobile application
- Integrate with banking APIs for automatic transaction imports
- Add advanced analytics and forecasting

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/finance-tracker.git
cd finance-tracker

# Install dependencies
pip install flask

# Run the application
python Finance_tracker.py
```

Visit `http://localhost:5000` in your browser.

## Requirements

- Python 3.7+
- Flask 3.0.0

