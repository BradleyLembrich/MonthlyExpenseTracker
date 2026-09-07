import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import font
from expense_manager import ExpenseManager

manager = ExpenseManager()

# --- Window setup ---

root = tk.Tk()
root.title("Monthly Expense Tracker")
root.geometry("300x300")
root.minsize(200, 210)

default_font = font.nametofont('TkTextFont')
bold_font = default_font.copy()
bold_font.config(weight=font.BOLD)


def confirm_quit() -> None:
    if messagebox.askyesno("Quit", f"Save before quitting?"):
        manager.save_expenses()
    root.destroy()

    
root.protocol("WM_DELETE_WINDOW", confirm_quit)

status_label = tk.Label(root, text="", font=bold_font)
status_label.pack(side=tk.BOTTOM, pady=5)


def show_status(message: str) -> None:
    status_label.config(text=message)
    root.after(2000, clear_status)


def clear_status() -> None:
    status_label.config(text="")    


# --- Expense list and scrollbar ---

treeview_frame = tk.Frame(root)
treeview_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

treeview = ttk.Treeview(
    treeview_frame, 
    columns=("name", "amount"), 
    show="headings",
    selectmode=tk.BROWSE,
    height=1
)


def refresh_treeview() -> None:
    for item in treeview.get_children():
        treeview.delete(item)
    sorted_expenses = sorted(manager.expenses, key=lambda expense: expense.name.casefold())
    for expense in sorted_expenses:
        treeview.insert("", tk.END, values=(expense.name, f"${expense.amount:.2f}"))


treeview.column("name", width=160)
treeview.column("amount", width=90, anchor=tk.E, stretch=False)
treeview.heading("name", text="Name")
treeview.heading("amount", text="Amount")

scrollbar = tk.Scrollbar(treeview_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
treeview.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=treeview.yview)

treeview.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

refresh_treeview()


def clear_selection(event):
    if event.widget not in (treeview, scrollbar, delete_button):
        treeview.selection_remove(treeview.selection())


root.bind("<Button-1>", clear_selection, add="+")

# --- Total display ---

total_frame = tk.Frame(root)

total_text_label = tk.Label(total_frame, text="Total:")
total_text_label.pack(side=tk.LEFT)

total_amount_label = tk.Label(
    total_frame,
    text=f"${manager.calculate_total():.2f}"
)
total_amount_label.pack(side=tk.RIGHT)

scrollbar_width = scrollbar.winfo_reqwidth()

total_frame.pack(fill=tk.X, padx=(5, scrollbar_width+5))


def refresh_total() -> None:
    total_amount_label.config(text=f"${manager.calculate_total():.2f}")


# --- Button menu ---

menu_frame = tk.Frame(root)
menu_frame.pack(side=tk.BOTTOM, pady=5)


def add_clicked() -> None:
    menu_frame.pack_forget()
    total_frame.pack_forget()
    add_frame.pack()


add_button = tk.Button(menu_frame, text="Add", command=add_clicked)
add_button.grid(row=0, column=0, padx=2)


def delete_clicked() -> None: 
    selected = treeview.selection()
    if not selected:
        return
    itemid = selected[0]
    values = treeview.item(itemid, "values")
    name = values[0]
    if not messagebox.askyesno("Delete", f"Are you sure you want to delete {name}?"):
        return
    if manager.delete_expense(name):
        refresh_treeview()
        refresh_total()
        update_delete_button()
        show_status(f"{name} deleted.")


def update_delete_button(event=None) -> None:
    if treeview.selection():
        delete_button.config(state=tk.NORMAL)
    else:
        delete_button.config(state=tk.DISABLED)


treeview.bind("<<TreeviewSelect>>", update_delete_button)

delete_button = tk.Button(
    menu_frame,
    text="Delete",
    command=delete_clicked,
    state=tk.DISABLED)
delete_button.grid(row=0, column=1, padx=2)


def save_clicked() -> None:
    try:
        manager.save_expenses()
        show_status("Save successful.")
    except OSError:
        messagebox.showerror("Save", "Save failed. Something went wrong.")


save_button = tk.Button(menu_frame, text="Save", command=save_clicked)
save_button.grid(row=0, column=2, padx=2)

# --- Add expense form ---

add_frame = tk.Frame(root)

name_label = tk.Label(add_frame, text="Name:")
name_label.pack()

name_entry = tk.Entry(add_frame)
name_entry.pack()

amount_label = tk.Label(add_frame, text="Amount:")
amount_label.pack()

amount_entry = tk.Entry(add_frame)
amount_entry.pack()

button_frame = tk.Frame(add_frame)
button_frame.pack(pady=5)


def back_clicked() -> None:
    add_frame.pack_forget()
    total_frame.pack(fill=tk.X, padx=(5, scrollbar_width+5))
    menu_frame.pack(side=tk.BOTTOM, pady=5)


back_button = tk.Button(button_frame, text="Back", command=back_clicked)
back_button.pack(side=tk.LEFT, padx=2)


def submit_clicked() -> None:
    name = name_entry.get().strip()
    if manager.get_expense(name):
        messagebox.showerror("Add", "Add failed. Name already exists.")
        return
    if not name:
        messagebox.showerror("Add", "Add failed. Expense must have name.")
        return
    amount = amount_entry.get()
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
    refresh_total()
    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    name_entry.focus_set()
    show_status(f"{name} added.")


submit_button = tk.Button(button_frame, text="Submit", command=submit_clicked)
submit_button.pack(side=tk.RIGHT, padx=2)

# Start event loop

root.mainloop() 