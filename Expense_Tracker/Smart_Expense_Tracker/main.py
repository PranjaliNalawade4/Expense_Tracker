from expense_manager import add_expense, delete_expense
from report import view_expenses, total_expense, category_report, budget_status

while True:

    print("\n===== Smart Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Report")
    print("5. Budget Status")
    print("6. Delete Expense")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        category_report()
        
    elif choice == "5":
           budget_status()

    elif choice == "6":
        delete_expense()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")