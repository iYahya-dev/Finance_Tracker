from flask import Flask, render_template, request, redirect, url_for, flash
import json
from datetime import datetime


class Transaction:
    """Represents a single financial transaction"""
    def __init__(self, tx_id, date, tx_type, category, amount, note):
        self.tx_id = tx_id
        self.date = date
        self.tx_type = tx_type
        self.category = category
        self.amount = amount
        self.note = note

    def to_dict(self):
        """Convert transaction object to dictionary for JSON serialization"""
        return {
            "tx_id": self.tx_id,
            "date": self.date,
            "type": self.tx_type,
            "category": self.category,
            "amount": self.amount,
            "note": self.note
        }


def load_transactions():
    """Load all transactions from JSON file"""
    with open("transactions.json", "r") as file:
        content = file.read().strip()
        if content == "":
            return []
        else:
            return json.loads(content)


transactions = load_transactions()


def generate_next_tx_id(transactions):
    """Generate sequential transaction ID (e.g., TX000001, TX000002)"""
    if transactions:
        last_tx = transactions[-1]
        last_tx_id = last_tx["tx_id"]
        number = int(last_tx_id[2:])  # Extract number from TX000005
        new_number = number + 1
    else:
        new_number = 1

    formatted_number = f"{new_number:06d}"  # Zero-padded 6 digits
    new_tx_id = "TX" + formatted_number
    return new_tx_id


def save_transactions(transactions):
    """Save transaction list to JSON file"""
    with open("transactions.json", "w") as file:
        json.dump(transactions, file, indent=4)


def add_expense(date, category, amount, note):
    """Add new expense transaction to the system"""
    transactions = load_transactions()
    tx_id = generate_next_tx_id(transactions)
    t = Transaction(tx_id, date, "EXPENSE", category, amount, note)
    transactions.append(t.to_dict())
    save_transactions(transactions)
    print("Expense added successfully.")


def list_transactions(month):
    """Return all transactions for a specific month (YYYY-MM format)"""
    all_tx = load_transactions()
    filtered = []

    for tx in all_tx:
        if tx["date"].startswith(month):
            filtered.append(tx)

    if not filtered:
        print("No transactions for this month.")
    else:
        for tx in filtered:
            print(f'{tx["tx_id"]} | {tx["date"]} | {tx["category"]} | {tx["amount"]} | {tx["note"]}')

    return filtered


def monthly_total_expense(month):
    """Calculate total expenses for a given month"""
    all_tx = load_transactions()
    total = 0
    
    for tx in all_tx:
        if tx["date"].startswith(month) and tx["type"] == "EXPENSE":
            total = total + tx["amount"]

    if not total:
        print("No transactions for this month.")
    if total:
        print("Your monthly expense is", total)

    return total


def delete_transaction(tx_id):
    """Remove a transaction by its ID"""
    all_tx = load_transactions()
    updated = []
    found = False
    
    for i in all_tx:
        if i["tx_id"] == tx_id:
            found = True
            continue
        updated.append(i)

    if found:
        save_transactions(updated)
        print("Your transaction has been deleted")
    else:
        print("Your transaction does not exist")


def load_income():
    """Load income records from JSON file"""
    try:
        with open("income.json", "r") as file:
            content = file.read().strip()
            if content == "":
                return []
            return json.loads(content)
    except FileNotFoundError:
        return []


def save_income(income):
    """Save income list to JSON file"""
    with open("income.json", "w") as file:
        json.dump(income, file, indent=4)


income = load_income()


def set_income(month, amount):
    """Set or update income for a specific month"""
    income_list = load_income()
    found = False

    for i in income_list:
        if i["month"] == month:
            found = True
            i["amount"] = amount
            break

    if not found:
        income_list.append({"month": month, "amount": amount})

    save_income(income_list)


def get_income(month):
    """Retrieve income amount for a specific month"""
    income_list = load_income()
    
    for i in income_list:
        if i["month"] == month:
            return i["amount"]
    
    return 0  # Default to 0 if no income is set


def monthly_dashboard(month):
    """Display monthly financial summary"""
    income = get_income(month)
    expense = monthly_total_expense(month)
    saving = income - expense

    print("----- Monthly Dashboard -----")
    print("Month:", month)
    print("Income:", income)
    print("Expense:", expense)
    print("Savings:", saving)
    print("----------------------------")


def monthly_category_totals(month):
    """Calculate spending totals grouped by category for a given month"""
    all_tx = load_transactions()
    category_totals = {}

    for tx in all_tx:
        if tx["date"].startswith(month) and tx["type"] == "EXPENSE":
            category = tx["category"]
            amount = tx["amount"]
            
            if category in category_totals:
                category_totals[category] = category_totals[category] + amount
            else:
                category_totals[category] = amount

    return category_totals


def load_budgets():
    """Load budget limits from JSON file"""
    try:
        with open("budgets.json", "r") as file:
            content = file.read().strip()
            if content == "":
                return []
            return json.loads(content)
    except FileNotFoundError:
        return []


def save_budgets(budgets):
    """Save budget list to JSON file"""
    with open("budgets.json", "w") as file:
        json.dump(budgets, file, indent=4)


budgets = load_budgets()


def set_budget(month, category, limit):
    """Set spending limit for a category in a specific month"""
    budgets_list = load_budgets()
    found = False

    for b in budgets_list:
        if b["month"] == month and b["category"] == category:
            found = True
            b["limit"] = limit
            break

    if not found:
        budgets_list.append({"month": month, "category": category, "limit": limit})

    save_budgets(budgets_list)


def check_budget_status(month):
    """Compare actual spending against budget limits for all categories"""
    budgets_list = load_budgets()
    category_spending = monthly_category_totals(month)
    results = {}

    for b in budgets_list:
        if b["month"] == month:
            category = b["category"]
            limit = b["limit"]
            spent = category_spending.get(category, 0)
            
            if spent > limit:
                status = "Over Budget"
            elif spent == limit:
                status = "At Limit"
            else:
                status = "Under Budget"

            results[category] = {
                "spent": spent,
                "limit": limit,
                "status": status
            }

    return results


def is_valid_date(date_str):
    """Validate date format (YYYY-MM-DD)"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_month(month_str):
    """Validate month format (YYYY-MM)"""
    try:
        datetime.strptime(month_str, "%Y-%m")
        return True
    except ValueError:
        return False


# CLI menu functions (optional - currently using Flask web interface)
def main_menu():
    while True:
        print("\n===== Finance Tracker =====")
        print("1. Add Expense")
        print("2. List Transactions")
        print("3. Monthly Total Expense")
        print("4. Delete Transaction")
        print("5. Set Income")
        print("6. Monthly Dashboard")
        print("7. Set Budget")
        print("8. Check Budget Status")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ").strip()
            if not is_valid_date(date):
                print("Invalid date format!")
                continue
            category = input("Category: ").strip()
            amount_str = input("Amount: ").strip()
            try:
                amount = float(amount_str)
            except ValueError:
                print("Amount must be a number!")
                continue
            note = input("Note: ").strip()
            add_expense(date, category, amount, note)

        elif choice == "2":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            list_transactions(month)

        elif choice == "3":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            monthly_total_expense(month)

        elif choice == "4":
            tx_id = input("Transaction ID: ").strip()
            delete_transaction(tx_id)

        elif choice == "5":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            amount_str = input("Income amount: ").strip()
            try:
                amount = float(amount_str)
            except ValueError:
                print("Amount must be a number!")
                continue
            set_income(month, amount)
            print("Income saved.")

        elif choice == "6":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            monthly_dashboard(month)

        elif choice == "7":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            category = input("Category: ").strip()
            limit_str = input("Budget limit: ").strip()
            try:
                limit = float(limit_str)
            except ValueError:
                print("Limit must be a number!")
                continue
            set_budget(month, category, limit)
            print("Budget saved.")

        elif choice == "8":
            month = input("Month (YYYY-MM): ").strip()
            if not is_valid_month(month):
                print("Invalid month format!")
                continue
            results = check_budget_status(month)
            
            if not results:
                print("No budgets set for this month.")
            else:
                print(f"\n--- Budget Status for {month} ---")
                for cat, data in results.items():
                    print(f"{cat}: ${data['spent']:.2f} / ${data['limit']:.2f} - {data['status']}")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


# Flask web application
app = Flask(__name__)
app.secret_key = "finance-tracker-secret-2026"


@app.route("/")
def home():
    """Home page with navigation links"""
    return render_template("index.html")


@app.route("/add-expense", methods=["GET", "POST"])
def add_expense_page():
    """Add new expense via web form"""
    if request.method == "POST":
        date = request.form.get("date", "").strip()
        category = request.form.get("category", "").strip()
        amount_str = request.form.get("amount", "").strip()
        note = request.form.get("note", "").strip()

        # Input validation
        if not is_valid_date(date):
            flash("Invalid date. Use YYYY-MM-DD.")
            return redirect(url_for("add_expense_page"))

        if category == "":
            flash("Category cannot be empty.")
            return redirect(url_for("add_expense_page"))

        try:
            amount = float(amount_str)
            if amount <= 0:
                flash("Amount must be greater than 0.")
                return redirect(url_for("add_expense_page"))
        except ValueError:
            flash("Amount must be a number.")
            return redirect(url_for("add_expense_page"))

        add_expense(date, category, amount, note)
        flash("Expense added successfully.")
        return redirect(url_for("transactions_page", month=date[:7]))

    return render_template("add_expense.html")


@app.route("/transactions", methods=["GET"])
def transactions_page():
    """View transactions filtered by month"""
    month = request.args.get("month", "").strip()

    if month and not is_valid_month(month):
        flash("Invalid month. Use YYYY-MM.")
        return redirect(url_for("transactions_page"))

    txs = []
    if month:
        txs = list_transactions(month)

    return render_template("transactions.html", month=month, txs=txs)


@app.route("/delete/<tx_id>", methods=["POST"])
def delete_tx_page(tx_id):
    """Delete a transaction by ID"""
    delete_transaction(tx_id)
    flash(f"Deleted {tx_id}")
    month = request.form.get("month", "").strip()
    if month:
        return redirect(url_for("transactions_page", month=month))
    return redirect(url_for("transactions_page"))


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard_page():
    """Monthly financial dashboard with charts"""
    data = None
    month = ""

    if request.method == "POST":
        month = request.form.get("month", "").strip()
        if not is_valid_month(month):
            flash("Invalid month. Use YYYY-MM.")
            return redirect(url_for("dashboard_page"))

        data = {
            "month": month,
            "income": get_income(month),
            "expense": monthly_total_expense(month),
        }
        data["savings"] = data["income"] - data["expense"]
        category_totals = monthly_category_totals(month)
    else:
        category_totals = {}

    return render_template("dashboard.html", data=data, month=month, category_totals=category_totals)


@app.route("/income", methods=["GET", "POST"])
def income_page():
    """Set monthly income"""
    if request.method == "POST":
        month = request.form.get("month", "").strip()
        amount_str = request.form.get("amount", "").strip()

        if not is_valid_month(month):
            flash("Invalid month. Use YYYY-MM.")
            return redirect(url_for("income_page"))

        try:
            amount = float(amount_str)
            if amount < 0:
                flash("Income cannot be negative.")
                return redirect(url_for("income_page"))
        except ValueError:
            flash("Income must be a number.")
            return redirect(url_for("income_page"))

        set_income(month, amount)
        flash("Income saved.")
        return redirect(url_for("income_page"))

    return render_template("income.html")


@app.route("/budget", methods=["GET", "POST"])
def budget_page():
    """Set budget limits by category"""
    if request.method == "POST":
        month = request.form.get("month", "").strip()
        category = request.form.get("category", "").strip()
        limit_str = request.form.get("limit", "").strip()

        if not is_valid_month(month):
            flash("Invalid month. Use YYYY-MM.")
            return redirect(url_for("budget_page"))

        if category == "":
            flash("Category cannot be empty.")
            return redirect(url_for("budget_page"))

        try:
            limit = float(limit_str)
            if limit <= 0:
                flash("Limit must be greater than 0.")
                return redirect(url_for("budget_page"))
        except ValueError:
            flash("Limit must be a number.")
            return redirect(url_for("budget_page"))

        set_budget(month, category, limit)
        flash("Budget saved.")
        return redirect(url_for("budget_page"))

    return render_template("budget.html")


@app.route("/budget-status", methods=["GET", "POST"])
def budget_status_page():
    """View budget versus actual spending comparison"""
    results = None
    month = ""

    if request.method == "POST":
        month = request.form.get("month", "").strip()
        if not is_valid_month(month):
            flash("Invalid month. Use YYYY-MM.")
            return redirect(url_for("budget_status_page"))

        results = check_budget_status(month)

    return render_template("budget_status.html", results=results, month=month)

if __name__ == "__main__":
    app.run()