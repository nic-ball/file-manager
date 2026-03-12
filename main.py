from tkinter import *
from tkinter import filedialog, messagebox
import pandas as pd

data = pd.read_excel("sample_products.xlsx")
product_data = data ["Product"].tolist()

root = Tk()
root.title('Excel Product Lookup')
root.geometry('520x260')

heading = Label(root, text='tKinter + Excel Example')
heading.pack()

listbox = Listbox(root)

# insert product into list box
for product in product_data:
    listbox.insert(END, product)

listbox.pack()


# def upload_excel():
#     global product_data

#     file_path = filedialog.askopenfilename(
#         title='Select and Excel file',
#         filetypes=[('Excel files', '*.xlsx *.xls')]
#     )
#     if not file_path:
#         return
#     try:
#         product_data = pd.read_excel(file_path)
#         status_label.config(
#             text=f'Now type a product name and click Search'
#         )
#     except Exception as error:
#         messagebox.showeror('FIle Error', str(error))

def search_product():
    if product_data is None:
        messagebox.showwarning('No file', 'PLease upload an Excel file first')
        return
    
    search_name = entry_product.get().strip().lower()
    matches = product_data[
        product_data['Product'].astype(str).lower() == search_name
    ]

    if matches.empty:
        result_label.config(text='Product not found')
        return

def on_button_click():
    upload_excel()


upload_button = Button(root, text='Upload Excel', command=lambda: on_button_click)
upload_button.pack(pady=10)

root.mainloop()
