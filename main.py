class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

def add_expense(expenses):
    while True:
        duplicate_found = False
        name = input("Enter name (c to cancel):")
        if name.lower() == "c":
            return #is return better here than break?
        for expense in expenses:
            if name.casefold() == expense.name.casefold():
                print("Name already exists, try again")
                duplicate_found = True
                break
        if duplicate_found:
            continue 
        while True:
            amount = input("Enter amount (c to cancel): ")
            if amount.lower() == "c":
                return
            try:
                amount = float(amount)
            except ValueError:
                print("Invalid entry. Try again")
                continue
            break
        new_expense = Expense(name,amount)
        expenses.append(new_expense)
        print(f"{name} added")
        return

def delete_expense(expenses):
    while True:
        match_found = False
        name = input("Enter name of expense to delete (c to cancel): ")
        if name.lower() == "c":
            break
        for expense in expenses:
            if name.casefold() == expense.name.casefold():
                expenses.remove(expense)
                print(f"{name} deleted")
                match_found = True
                break
        if match_found:
            break
        else:
            print("No match found, try again")

def display_expenses(expenses):
    print("All expenses: ")
    for expense in expenses:
        print(f"{expense.name}: ${expense.amount}")   

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense.amount
    return total

def main():
    expenses = []
    while True:
        print("Main menu:\n1. Add expense\n2. Delete expense\n3. View all expensive\n4. View total\n5. Quit")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid entry. Try again")
            continue
        if choice not in range(1, 6): 
            print("Invalid entry. Try again")
            continue
        match choice:
            case 1:
                add_expense(expenses)
            case 2:
                delete_expense(expenses)
            case 3:
                display_expenses(expenses) 
            case 4:
                total = calculate_total(expenses)
                print(f"Total:\n{total}")
            case 5:
                print("Quitting")
                break

main()


