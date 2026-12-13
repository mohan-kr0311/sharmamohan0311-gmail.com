import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import date

# File Handling

FILE_NAME = "expenses.json"


def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Function

def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for i, expense in enumerate(expenses, start=1):
        table.insert(
            "",
            "end",
            values=(
                i,
                expense["name"],
                expense["price"],
                expense["date"]
            )
        )


def clear_entry():
    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)


def save_record():
    name = name_entry.get()
    price = price_entry.get()
    purchase_date = date_entry.get()

    if name == "" or price == "" or purchase_date == "":
        messagebox.showwarning(
            "Warning",
            "Please fill all fields"
        )
        return

    try:
        price = float(price)
        if price < 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid positive price"
        )
        return

    expense = {
        "name": name,
        "price": price,
        "date": purchase_date
    }

    expenses.append(expense)
    save_data()
    refresh_table()
    clear_entry()

    messagebox.showinfo(
        "Success",
        "Expense saved successfully"
    )


def select_record(event):
    selected = table.selection()

    if not selected:
        return

    values = table.item(selected[0], "values")

    clear_entry()

    name_entry.insert(0, values[1])
    price_entry.insert(0, values[2])
    date_entry.insert(0, values[3])


def update_record():
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a record to update"
        )
        return

    index = table.index(selected[0])

    name = name_entry.get()
    price = price_entry.get()
    purchase_date = date_entry.get()

    if name == "" or price == "" or purchase_date == "":
        messagebox.showwarning(
            "Warning",
            "Please fill all fields"
        )
        return

    try:
        price = float(price)
        if price < 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid price"
        )
        return

    expenses[index] = {
        "name": name,
        "price": price,
        "date": purchase_date
    }

    save_data()
    refresh_table()
    clear_entry()

    messagebox.showinfo(
        "Success",
        "Record updated successfully"
    )


def delete_record():
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a record to delete"
        )
        return

    index = table.index(selected[0])

    expenses.pop(index)

    save_data()
    refresh_table()
    clear_entry()

    messagebox.showinfo(
        "Success",
        "Record deleted successfully"
    )


def total_balance():
    total = sum(expense["price"] for expense in expenses)

    messagebox.showinfo(
        "Total Balance",
        f"Total Expenses: ₹{total:.2f}"
    )


def current_date():
    date_entry.delete(0, tk.END)
    date_entry.insert(0, str(date.today()))


# -------------------------------
# Main Window
# -------------------------------

root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("750x500")
root.configure(bg="lightgray")

expenses = load_data()

# -------------------------------
# Title
# -------------------------------

title = tk.Label(
    root,
    text="Personal Expense Tracker",
    font=("Arial", 20, "bold"),
    bg="lightgray"
)

title.pack(pady=15)

# -------------------------------
# Table
# -------------------------------

columns = ("Serial No", "Item Name", "Item Price", "Purchase Date")

table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=10
)

for column in columns:
    table.heading(column, text=column)
    table.column(column, width=160)

table.pack(pady=10, padx=10, fill="x")

table.bind("<<TreeviewSelect>>", select_record)

# -------------------------------
# Input Frame
# -------------------------------

input_frame = tk.Frame(root, bg="lightgray")
input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="ITEM NAME",
    bg="lightgray"
).grid(row=0, column=0, padx=10, pady=5)

name_entry = tk.Entry(input_frame, width=25)
name_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(
    input_frame,
    text="ITEM PRICE",
    bg="lightgray"
).grid(row=1, column=0, padx=10, pady=5)

price_entry = tk.Entry(input_frame, width=25)
price_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(
    input_frame,
    text="PURCHASE DATE",
    bg="lightgray"
).grid(row=2, column=0, padx=10, pady=5)

date_entry = tk.Entry(input_frame, width=25)
date_entry.grid(row=2, column=1, padx=10, pady=5)

# -------------------------------
# Buttons
# -------------------------------

button_frame = tk.Frame(root, bg="lightgray")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Save Record",
    width=15,
    command=save_record
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Clear Entry",
    width=15,
    command=clear_entry
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Update",
    width=15,
    command=update_record
).grid(row=0, column=2, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Delete",
    width=15,
    command=delete_record
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Total Balance",
    width=15,
    command=total_balance
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Current Date",
    width=15,
    command=current_date
).grid(row=1, column=2, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Exit",
    width=15,
    command=root.destroy
).grid(row=2, column=1, padx=5, pady=5)

# Load existing records
refresh_table()

root.mainloop()