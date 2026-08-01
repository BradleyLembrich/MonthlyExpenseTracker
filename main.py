class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

def add_expense(expenses):
    while True:
        duplicate_found = False
        name = input("Enter name: ")
        for expense in expenses:
            if name.casefold() == expense.name.casefold():
                print("Name already exists, try again")
                duplicate_found = True
                break
        if duplicate_found:
            continue 
        amount = float(input("Enter amount: "))
        new_expense = Expense(name,amount)
        expenses.append(new_expense)
        break

def main():
    expenses = []
    while True:
        print("Expense Tracker\n1. Add expense\n2. Delete expense\n3. View all expensive\n4. View total\n5. Quit")
        choice = int(input("Enter choice: "))
        match choice:
            case 1:
                add_expense(expenses)
            case 2:
                print("Deleting expense")
            case 3:
                print("Viewing all expenses")
                for expense in expenses:
                    print(f"{expense.name}: ${expense.amount}")   
            case 4:
                print("Viewing total")
            case 5:
                print("Quitting")
                break

main()


