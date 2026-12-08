import json
import os

folder_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder_path, "expense.json")

expenses = []

if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
    with open(file_path, "r") as f:
        data = json.load(f)
        if isinstance(data, list):
            expenses = data

while True:
    ch = int(input("\nEnter 1: To add items\nEnter 2: To see the Expense\nEnter 3: Exit\nChoice: "))
    
    if ch == 1:
        item = input("Enter Item: ")
        amount = int(input("Enter Amount: "))
        
        expenses.append({"item": item, "amount": amount})
        
        with open(file_path, "w") as f:
            json.dump(expenses, f, indent=4)
        print("Saved!")

    elif ch == 2:
        print("\n--- Your Expenses ---")
        if len(expenses) == 0:
            print("No expenses have been added yet!")
        else:
            total = 0
            for x in expenses:
                print(f"Item: {x['item']} | Amount: ₹{x['amount']}")
                total = total + x['amount']
            print(f"Total Expense: ₹{total}")

    elif ch == 3:
        print("Bye!")
        break
    else:
        print("Wrong choice! Please Enter 1, 2, or 3.")