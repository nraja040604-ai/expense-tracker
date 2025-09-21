import csv
from datetime import datetime
from collections import defaultdict

FILENAME = "expenses.csv"

# Function to add an expense
def add_expense():
    amount = input("Enter amount spent (₹): ")
    category = input("Enter category (Food, Travel, etc.): ")
    note = input("Enter a note (optional): ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, note])

    print("✅ Expense saved!")

# Function to view all expenses
def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            total = 0
            print("\n--- All Expenses ---")
            for row in reader:
                print(f"{row[0]} | ₹{row[1]} | {row[2]} | {row[3]}")
                total += float(row[1])
            print(f"\n💰 Total Spent: ₹{total}\n")
    except FileNotFoundError:
        print("⚠ No expenses recorded yet. Please add some first.")

# Function to view category summary
def category_summary():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            totals = defaultdict(float)
            for row in reader:
                totals[row[2]] += float(row[1])

            print("\n--- Category Summary ---")
            for category, amount in totals.items():
                print(f"{category}: ₹{amount}")
    except FileNotFoundError:
        print("⚠ No expenses recorded yet.")

# Function to view monthly summary
def monthly_summary():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            totals = defaultdict(float)
            for row in reader:
                date = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
                month = date.strftime("%Y-%m")  # format: YYYY-MM
                totals[month] += float(row[1])

            print("\n--- Monthly Summary ---")
            for month, amount in totals.items():
                print(f"{month}: ₹{amount}")
    except FileNotFoundError:
        print("⚠ No expenses recorded yet.")

# Main program loop
def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Monthly Summary")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.")

if __name__ == "__main__":
    main()


