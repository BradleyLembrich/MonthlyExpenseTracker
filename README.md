# Monthly Expense Tracker

A monthly expense tracker written in Python with both graphical and command-line interface options.

## Screenshot

![Monthly Expense Tracker](Screenshot.png)

## Features

- Add expenses with a name and amount
- Delete existing expenses
- View all expenses alphabetically
- View the total amount of all expenses
- Save and load expenses using JSON
- Tkinter GUI
- CLI

## Project Structure

- `main.py` - Default entry point: Tkinter graphical interface 
- `cli.py` - Optional command-line interface
- `expense_manager.py` - Expense and ExpenseManager classes, business logic, and file persistence

## Data storage

Expenses are stored locally in `expenses.json`.

The file is created when expenses are saved.

## Requirements

- Python 3.10+
- Tkinter

## Running the program

### GUI: (recommended)

```bash
python main.py
```

### CLI:

```bash
python cli.py
```