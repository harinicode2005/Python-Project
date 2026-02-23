import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food/Travel/Other): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!\n")


def view_expenses():
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            print("\nID | Date       | Category | Amount | Description")
            print("-" * 60)
            for index, row in enumerate(reader):
                print(f"{index}  | {row[0]} | {row[1]} | ₹{row[2]} | {row[3]}")
    except FileNotFoundError:
        print("No expenses found.\n")


def monthly_total():
    total = 0
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                total += float(row[2])
        print(f"\nTotal Expense: ₹{total}\n")
    except FileNotFoundError:
        print("No expenses found.\n")


def category_total():
    totals = {}
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                category = row[1]
                amount = float(row[2])
                totals[category] = totals.get(category, 0) + amount

        print("\nCategory-wise Total:")
        for cat, amt in totals.items():
            print(f"{cat}: ₹{amt}")
        print()
    except FileNotFoundError:
        print("No expenses found.\n")


def delete_expense():
    rows = []
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        view_expenses()
        index = int(input("Enter ID to delete: "))

        if 0 <= index < len(rows):
            rows.pop(index)
            with open(FILE_NAME, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(rows)
            print("Expense deleted successfully!\n")
        else:
            print("Invalid ID.\n")

    except FileNotFoundError:
        print("No expenses found.\n")


def main():
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Total")
        print("4. Category-wise Total")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_total()
        elif choice == "4":
            category_total()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.\n")


main()