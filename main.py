import json
import os

class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount


class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.load_expenses()

    def add_expense(self):
        while True:
            duplicate_found = False
            name = input("Enter name (c to cancel): ")
            if name.lower() == 'c':
                return
            for expense in self.expenses:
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
            self.expenses.append(new_expense)
            print(f"{name} added")
            return

    def delete_expense(self):
        while True:
            match_found = False
            name = input("Enter name of expense to delete (c to cancel): ")
            if name.lower() == 'c':
                break
            for expense in self.expenses:
                if name.casefold() == expense.name.casefold():
                    self.expenses.remove(expense)
                    print(f"{name} deleted")
                    match_found = True
                    break
            if match_found:
                break
            else:
                print("No match found, try again")

    def display_expenses(self):
        print("All expenses:")
        if not self.expenses:
            print("None")
            return
        for expense in self.expenses:
            print(f"{expense.name}: ${expense.amount:,.2f}")  

    def calculate_total(self):
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return total
    
    # JSON Serialization
    def expense_to_dict(self, expense):   # Convert single expense from object to dict
        return {
            'name': expense.name,
            'amount': expense.amount
        }
    def save_expenses(self):
        expenses_dicts = []
        for expense in self.expenses:    # Convert list from objects to dicts
            expense_dict = self.expense_to_dict(expense)
            expenses_dicts.append(expense_dict)
        with open('expenses.json', 'w') as file:
            json.dump(expenses_dicts, file, indent = 4)
        print("Expenses saved")

    # JSON Deserialization
    def dict_to_expense(self, expense_dict):  # Convert single expense from dict to object
        return Expense(expense_dict['name'], expense_dict['amount'])
    def load_expenses(self):
        if not os.path.exists('expenses.json'):
            return []
        with open('expenses.json', 'r') as file:
            expense_dicts = json.load(file)
        for expense_dict in expense_dicts:  # Convert list from dicts to objects
            expense = self.dict_to_expense(expense_dict)
            self.expenses.append(expense)

    def confirm_quit(self):
        while True:
            choice = input("Save before quitting (c to cancel)? (y/n) ")
            if choice.lower() == 'y':
                self.save_expenses()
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
    manager = ExpenseManager()
    while True:
        choice = get_menu_choice()
        match choice:
            case 1:
                manager.add_expense()
            case 2:
                manager.delete_expense()
            case 3:
                manager.display_expenses() 
            case 4:
                total = manager.calculate_total()
                print(f"Total:\n${total:,.2f}")
            case 5:
                manager.save_expenses()
            case 6:
                if manager.confirm_quit():        
                    print("Quitting")    
                    break


main()


