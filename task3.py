print("\n==========================================")
print("      PYTHON EXPENSE TRACKER 2.0")
print("          TASK 3")
print("==========================================\n")
import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])


# Add Expense
def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category (Food/Travel/Shopping): ")
    amount = float(input("Enter Amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    print("\n✅ Expense Added Successfully!\n")


# View Expenses
def view_expenses():
    print("\n========== All Expenses ==========\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print("{:<15} {:<15} {:<10}".format(*row))

    print()


# Search by Category
def search_category():
    search = input("Enter Category to Search: ").lower()

    print("\nMatching Expenses:\n")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[1].lower() == search:
                print("{:<15} {:<15} {:<10}".format(*row))
                found = True

    if not found:
        print("No expenses found.")

    print()


# Total per Category
def total_category():
    search = input("Enter Category: ").lower()

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[1].lower() == search:
                total += float(row[2])

    print(f"\n💰 Total {search.title()} Expense = ₹{total}\n")


# Monthly Spending
def monthly_spending():
    month = input("Enter Month (MM): ")

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0].split("-")[1] == month:
                total += float(row[2])

    print(f"\n📅 Total Spending for Month {month} = ₹{total}\n")


# Main Menu
while True:

    print("========== Expense Tracker 2.0 ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search by Category")
    print("4. Total per Category")
    print("5. Monthly Spending")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_category()

    elif choice == "4":
        total_category()

    elif choice == "5":
        monthly_spending()

    elif choice == "6":
        print("\n🎉 Task 3 Completed Successfully!")
        break

    else:
        print("\n❌ Invalid Choice! Try Again.\n")