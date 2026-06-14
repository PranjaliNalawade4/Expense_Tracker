from expense_manager import load_expenses


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n----- Expenses -----")

    for i, expense in enumerate(expenses, 1):
        print(
            f"{i}. {expense['name']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']} | "
            f"{expense['date']}"
        )


def total_expense():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expense: ₹{total}")
    
    

def category_report():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\n===== Category Report =====")

    for category, total in category_totals.items():
        print(f"{category}: ₹{total}")
        
        
def budget_status():

    expenses = load_expenses()

    budget = float(input("Enter your budget: ₹"))

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nBudget: ₹{budget}")
    print(f"Current Spending: ₹{total}")

    if total > budget:
        print(f"⚠ Budget Exceeded by ₹{total - budget}")

    else:
        print(f"₹{budget - total} remaining in budget")