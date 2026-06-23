# Expense Tracker App

expenses = []  # List to store expenses

print("Welcome to the Expense Tracker App!")

while True:
    print("\n===== MENU =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Expense
    if choice == "1":
        date = input("Enter the date (YYYY-MM-DD): ")
        category = input("Enter the category (e.g., Food, Transport, Entertainment): ")
        description = input("Enter the description: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added successfully!")

    # 2. View Expenses
    elif choice == "2":
        if not expenses:
            print("No expenses recorded.")
        else:
            print("\n===== All Expenses =====")
            for expense in expenses:
                print(
                    f"Date: {expense['date']}, "
                    f"Category: {expense['category']}, "
                    f"Description: {expense['description']}, "
                    f"Amount: ${expense['amount']:.2f}"
                )

    # 3. View Total Expense
    elif choice == "3":
        total_expense = sum(expense["amount"] for expense in expenses)
        print(f"Total Expense: ${total_expense:.2f}")

    # 4. Exit
    elif choice == "4":
        print("Exiting the Expense Tracker App. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")