from tkinter import *
from tkinter import ttk, messagebox
from openpyxl import load_workbook

def on_item_select(event):
    selected_item = tree.focus()
    item_values = tree.item(selected_item, "values")

    if item_values:
        messagebox.showinfo("selection", f"you selected: {item_values}")

file_name = "student_data.xlsx"
workbook = load_workbook(file_name)
sheet = workbook.active  # Currently active sheet

# Create GUI
root = Tk()
root.title('Excel to Treeview Example')
root.geometry('500x300')

columns = []

# Get column heading first
for cell in sheet[1]:
    columns.append(cell.value)

tree = ttk.Treeview(root, columns=columns, show="headings")

# set headings and columns
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor=CENTER)

# Insert Excel Rows
for row in sheet.iter_rows(min_row=2, values_only=True):
    tree.insert("", END, values=row)

tree.pack(fill="both", expand=True, padx=10, pady=10)

tree.bind("<<TreeviewSelect>>", on_item_select)
root.mainloop()
