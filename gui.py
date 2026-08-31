# from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from expense_manager import ExpenseManager

manager = ExpenseManager()

root = tk.Tk()
root.title("Expense Tracker")



list_frame = tk.Frame(root)
list_frame.pack()

treeview = ttk.Treeview(
    list_frame, 
    columns=('name', 'amount'), 
    show='headings',
    selectmode = 'browse')

def refresh_treeview():
    for item in treeview.get_children():
        treeview.delete(item)
    for expense in manager.expenses:
        treeview.insert('','end', values=(expense.name, f"${expense.amount:.2f}"))

treeview.heading('name', text="Name")
treeview.heading('amount', text="Amount")

treeview.pack(side=tk.LEFT, fill=tk.BOTH)

# Populate treeview
refresh_treeview()

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
treeview.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=treeview.yview)



menu_frame = tk.Frame(root)
menu_frame.pack()

def add_clicked():
    menu_frame.pack_forget()
    add_frame.pack()

add_button = tk.Button(
    menu_frame,
    text="Add",
    command=add_clicked)
add_button.grid(row=0, column=0)

def delete_clicked(): 
    selected = treeview.selection()
    if not selected:
        return
    itemid = selected[0]
    values = treeview.item(itemid,"values")
    name = values[0]
    if not messagebox.askyesno("Delete", f"Are you sure you want to delete {name}?"):
        return
    if manager.delete_expense(name):
        refresh_treeview()
        update_delete_button()

def update_delete_button(event=None):
    if treeview.selection():
        delete_button.config(state="normal")
    else:
        delete_button.config(state="disabled")

treeview.bind("<<TreeviewSelect>>", update_delete_button)

delete_button = tk.Button(
    menu_frame,
    text="Delete",
    command=delete_clicked,
    state="disabled")
delete_button.grid(row=0, column=1)

def save_clicked():
    try:
        manager.save_expenses()
        messagebox.showinfo("Save", "Saved successfully.")
    except OSError:
        messagebox.showerror("Save", "Save failed. Something went wrong.")

save_button = tk.Button(
    menu_frame,
    text="Save",
    command=save_clicked)
save_button.grid(row=0, column=2)



add_frame = tk.Frame(root)

name_label = tk.Label(add_frame, text="Name:")
name_label.pack()

name_entry = tk.Entry(add_frame)
name_entry.pack()

amount_label = tk.Label(add_frame, text="Amount:")
amount_label.pack()

amount_entry = tk.Entry(add_frame)
amount_entry.pack()

def back_clicked():
    add_frame.pack_forget()
    menu_frame.pack()

back_button = tk.Button(
    add_frame,
    text="Back",
    command=back_clicked
)
back_button.pack()

def submit_clicked():
    name = name_entry.get()
    amount = amount_entry.get()
    if manager.get_expense(name):
        messagebox.showerror("Add", "Add failed. Name already exists.")
        return
    if not name:
        messagebox.showerror("Add", "Add failed. Expense must have name.")
        return
    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Add", "Add failed. Invalid amount.")
        return
    if amount <= 0:
        messagebox.showerror("Add", "Add failed. Invalid amount.")
        return
    manager.add_expense(name, amount)
    refresh_treeview()
    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    name_entry.focus_set()

submit_button = tk.Button(
    add_frame,
    text="Submit",
    command=submit_clicked)
submit_button.pack()


    
root.mainloop() 