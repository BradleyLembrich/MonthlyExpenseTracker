from __future__ import annotations
import json
import os


class Expense:
    def __init__(self, name: str, amount: float):
        self.name = name
        self.amount = amount
    def to_dict(self) -> dict:  # Convert Expense object to dictionary
        return {
            'name': self.name,
            'amount': self.amount
        }
    @classmethod
    def from_dict(cls, expense_dict: dict) -> Expense:  # Convert dictionary to Expense object
        return cls(expense_dict['name'], expense_dict['amount'])


class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.load_expenses()

    # JSON deserialization
    def load_expenses(self) -> None:
        if not os.path.exists('expenses.json'):
            return
        with open('expenses.json', 'r') as file:
            for expense_dict in json.load(file):  # Convert list from dictionaries to Expense objects
                expense = Expense.from_dict(expense_dict)
                self.expenses.append(expense)
    
    def add_expense(self, name: str, amount: float) -> bool:
        if not name.strip():
            return False
        if self.get_expense(name):
            return False
        if amount <= 0:
            return False
        self.expenses.append(Expense(name, amount))
        return True 

    def get_expense(self, name: str) -> Expense | None:
        for expense in self.expenses:
            if expense.name.casefold() == name.casefold():   
                return expense
        return None

    def delete_expense(self, name: str) -> bool:
        expense = self.get_expense(name)
        if expense is None:
            return False
        self.expenses.remove(expense)
        return True
            
    def calculate_total(self) -> float:
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return total
    
    # JSON Serialization
    def save_expenses(self) -> None:
        expenses_dicts = []
        for expense in self.expenses:   # Convert list from Expense objects to dictionaries
            expenses_dicts.append(expense.to_dict())
        with open('expenses.json', 'w') as file:
            json.dump(expenses_dicts, file, indent = 4)