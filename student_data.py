from tkinter import *
from tkinter import ttk, messagebox
from openpyxl import load_workbook

def on_item_select(event):
    selected_item = tree.focus()
    item_values = tree.item(selected_item, "values")

    if item_values:
        messagebox.showinfo("selection", f"you selected: {item_values}")

def add_student():
    name = name_entry.get()
    course = course_entry.get()
    age = age_entry.get()
    tree.insert("", "end", values=(name, course, age))
    # Update Excel
    sheet.append([name, course, age])
    workbook.save("student_data.xlsx")

def delete_student():
    selected_items = tree.selection()
    if selected_items:
        # Sort items by their index to delete from bottom to top, avoiding index shifting issues
        items_to_delete = sorted(selected_items, key=lambda x: tree.index(x), reverse=True)
        for item in items_to_delete:
            row_idx = tree.index(item) + 2
            tree.delete(item)
            sheet.delete_rows(row_idx)
        workbook.save("student_data.xlsx")
    else:
        print("Please select a student to delete")

file_name = "student_data.xlsx"
workbook = load_workbook(file_name)
sheet = workbook.active  # Currently active sheet

# Create GUI
root = Tk()
root.title('Excel to Treeview Example')
root.geometry('500x300')

# Input frame
input_frame = Frame(root)
input_frame.pack(pady=10)

Label(input_frame, text="name").grid(row=0, column=0, padx=5)
name_entry = Entry(input_frame)
name_entry.grid(row=0, column=1, padx=5)

Label(input_frame, text="course").grid(row=1, column=0, padx=5)
course_entry = Entry(input_frame)
course_entry.grid(row=1, column=1, padx=5)

Label(input_frame, text="age").grid(row=2, column=0, padx=5)
age_entry = Entry(input_frame)
age_entry.grid(row=2, column=1, padx=5)

add_button = Button(input_frame, text="Add Student", command=add_student)
add_button.grid(row=3, column=0,columnspan=2, padx=5)

delete_button = Button(input_frame, text="Delete Student", command=delete_student)
delete_button.grid(row=4, column=0,columnspan=2, padx=5)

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
