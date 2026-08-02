import json
import os

class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount


# JSON Serialization
def expense_to_dict(expense):   # Convert single expense from object to dict
    return {
        'name': expense.name,
        'amount': expense.amount
    }
def save_expenses(expenses):
    expenses_dicts = []
    for expense in expenses:    # Convert list from objects to dicts
        expense_dict = expense_to_dict(expense)
        expenses_dicts.append(expense_dict)
    with open('expenses.json', 'w') as file:
        json.dump(expenses_dicts, file, indent = 4)
    print("Expenses saved")


# JSON Deserialization
def dict_to_expense(expense_dict):  # Convert single expense from dict to object
    return Expense(expense_dict['name'], expense_dict['amount'])
def load_expenses():
    if not os.path.exists('expenses.json'):
        return []
    expenses = []
    with open('expenses.json', 'r') as file:
        expense_dicts = json.load(file)
    for expense_dict in expense_dicts:  # Convert list from dicts to objects
        expense = dict_to_expense(expense_dict)
        expenses.append(expense)
    return expenses


def add_expense(expenses):
    while True:
        duplicate_found = False
        name = input("Enter name (c to cancel): ")
        if name.lower() == 'c':
            return
        for expense in expenses:
            if name.casefold() == expense.name.casefold():
                print("Name already exists, try again")
                duplicate_found = True
                break
        if duplicate_found:
            continue 
        while True:
            amount = input("Enter amount (c to cancel): ")
            if amount.lower() == 'c':
                return
            try:
                amount = float(amount)
            except ValueError:
                print("Invalid entry. Try again")
                continue
            break
        new_expense = Expense(name, amount)
        expenses.append(new_expense)
        print(f"{name} added")
        return


def delete_expense(expenses):
    while True:
        match_found = False
        name = input("Enter name of expense to delete (c to cancel): ")
        if name.lower() == 'c':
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
    print("All expenses:")
    if not expenses:
        print("None")
        return
    for expense in expenses:
        print(f"{expense.name}: ${expense.amount:,.2f}")  


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense.amount
    return total


def confirm_quit(expenses):
    while True:
        choice = input("Save before quitting (c to cancel)? (y/n) ")
        if choice.lower() == 'y':
            save_expenses(expenses)
            return True
        if choice.lower() == 'n':
            return True
        if choice.lower() == 'c':
            return False
        print("Invalid entry. Try again")


def get_menu_choice():
    print()
    print("Main menu:\n1. Add expense\n2. Delete expense\n3. View all expenses\n4. View total\n5. Save\n6. Quit")
    while True:
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid entry. Try again")
            continue
        if choice not in range(1, 7): 
            print("Invalid entry. Try again")
            continue
        print()
        return choice


def main():
    expenses = load_expenses()
    while True:
        choice = get_menu_choice()
        match choice:
            case 1:
                add_expense(expenses)
            case 2:
                delete_expense(expenses)
            case 3:
                display_expenses(expenses) 
            case 4:
                total = calculate_total(expenses)
                print(f"Total:\n${total:,.2f}")
            case 5:
                save_expenses(expenses)
            case 6:
                if confirm_quit(expenses):        
                    print("Quitting")    
                    break


main()


