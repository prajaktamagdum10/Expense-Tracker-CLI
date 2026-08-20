expenses = []

while (True):
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3.Total Expenses")
    print("4. Exit")

    choice = int (input("Enter your choice (1-4): "))

    if choice == 1:
        name = input("Enter expense name: ")
        amount = float(input("Enter expense amount: "))

        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == 2:
        print("Your Expenses:")
        for item in expenses:
            print(f"{item[0]}: Rs. {item[1]:}")

    elif choice == 3:
        Total=0
        for item in expenses:
            Total += item[1]
        print(f"Total Expenses: Rs. {Total}")   

    elif choice == 4:
        print("Thank You! You are exiting the Expense Tracker.")
        break  

    else:
        print("Invalid choice! Please try again.")      
