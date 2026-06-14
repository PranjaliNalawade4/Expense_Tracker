import json
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    expenses = load_expenses()

    name = input("Expense Name: ")
    category = input("Category: ")
    amount = float(input("Amount: "))

    expense = {
        "name": name,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense Added Successfully!")
    
    
def delete_expense():

    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses to delete.")
        return

    print("\nExpenses:")

    for i, expense in enumerate(expenses, 1):

        print(
            f"{i}. {expense['name']} | "
            f"₹{expense['amount']}"
        )

    choice = int(input("Enter expense number to delete: "))

    if 1 <= choice <= len(expenses):

        removed = expenses.pop(choice - 1)

        save_expenses(expenses)

        print(
            f"{removed['name']} deleted successfully!"
        )

    else:
        print("Invalid number.")