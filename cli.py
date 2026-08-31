from expense_manager import ExpenseManager


def get_menu_choice() -> int:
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


def add_expense_cli(manager: ExpenseManager) -> None:
    while True:
        name = input("Enter name (c to cancel): ")
        if name.lower() == 'c':
            return
        if manager.get_expense(name):
            print("Name already exists, try again")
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
            if manager.add_expense(name, amount):
                print(f"{name} added")
                return
            print("Invalid entry. Try again")


def delete_expense_cli(manager: ExpenseManager) -> None:
    while True:
        name = input("Enter name of expense to delete (c to cancel): ")
        if name.lower() == 'c':
            return
        if manager.delete_expense(name):
            print(f"{name} deleted")
            return
        print("No match found. Try again")


def display_expenses_cli(manager: ExpenseManager) -> None:
    print("All expenses:")
    if not manager.expenses:
        print("None")
        return
    for expense in manager.expenses:
        print(f"{expense.name}: ${expense.amount:,.2f}")


def display_total_cli(manager: ExpenseManager) -> None:
    total = manager.calculate_total()
    print(f"Total:\n${total:,.2f}")


def save_expenses_cli(manager: ExpenseManager) -> None:
    try:
        manager.save_expenses()
        print("Expenses saved")
    except OSError:
        print("Unable to save expenses")


def confirm_quit_cli(manager: ExpenseManager) -> bool:
    while True:
        choice = input("Save before quitting (c to cancel)? (y/n) ")
        if choice.lower() == 'y':
            manager.save_expenses()
            print("Expenses saved")
            return True
        if choice.lower() == 'n':
            return True
        if choice.lower() == 'c':
            return False
        print("Invalid entry. Try again")


def run_cli():
    manager = ExpenseManager()
    while True:
        choice = get_menu_choice()
        match choice:
            case 1:
                add_expense_cli(manager)
            case 2:
                delete_expense_cli(manager)
            case 3:
                display_expenses_cli(manager) 
            case 4:
                display_total_cli(manager)
            case 5:
                save_expenses_cli(manager)
            case 6:
                if confirm_quit_cli(manager):        
                    print("Quitting")    
                    break


run_cli()


