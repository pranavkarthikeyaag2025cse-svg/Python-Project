import tkinter as tk
from tkinter import messagebox, ttk, simpledialog

# ------------------ DATA ------------------
farmers = {}
products = []
orders = []

# ------------------ MAIN WINDOW ------------------
root = tk.Tk()
root.title("🌾 Smart Farmer Connect")
root.geometry("900x600")
root.configure(bg="#e6f2e6")

style = ttk.Style()
style.theme_use("clam")

selected_index = None

# ------------------ FUNCTIONS ------------------
def register_farmer():
    name = entry_name.get()
    location = entry_location.get()

    if name == "" or location == "" or name == "Farmer Name":
        messagebox.showerror("Error", "All fields required")
        return

    farmers[name] = location
    messagebox.showinfo("Success", "Farmer Registered Successfully")
    entry_name.delete(0, tk.END)
    entry_location.delete(0, tk.END)


def add_product():
    farmer = entry_farmer.get()
    product = entry_product.get()
    price = entry_price.get()
    qty = entry_qty.get()

    if farmer not in farmers:
        messagebox.showerror("Error", "Farmer not registered")
        return

    if qty == "" or qty == "Qty":
        messagebox.showerror("Error", "Enter quantity")
        return

    products.append((farmer, product, price, qty))
    messagebox.showinfo("Success", "Product Added")


def view_products():
    tree.delete(*tree.get_children())
    for p in products:
        tree.insert("", "end", values=(p[0], farmers.get(p[0], ""), p[1], p[2], p[3]))


def select_product(event):
    global selected_index
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected, "values")
    entry_upd_farmer.delete(0, tk.END)
    entry_upd_product.delete(0, tk.END)
    entry_upd_price.delete(0, tk.END)
    entry_upd_qty.delete(0, tk.END)

    entry_upd_farmer.insert(0, values[0])
    entry_upd_product.insert(0, values[2])
    entry_upd_price.insert(0, values[3])
    entry_upd_qty.insert(0, values[4])

    for i, p in enumerate(products):
        if (
            p[0] == values[0]
            and p[1] == values[2]
            and p[2] == values[3]
            and str(p[3]) == str(values[4])
        ):
            selected_index = i
            break


def update_product():
    global selected_index
    if selected_index is None:
        messagebox.showerror("Error", "Select product to edit")
        return

    farmer = entry_upd_farmer.get()
    product = entry_upd_product.get()
    price = entry_upd_price.get()
    qty = entry_upd_qty.get()

    if qty == "" or qty == "Qty":
        messagebox.showerror("Error", "Enter quantity")
        return

    products[selected_index] = (farmer, product, price, qty)
    messagebox.showinfo("Success", "Product Updated")
    view_products()


def place_order():
    selected = tree.focus()
    if not selected:
        messagebox.showerror("Error", "Select product")
        return

    qty = simpledialog.askstring("Qty", "Enter quantity:")
    if not qty or qty.strip() == "":
        messagebox.showerror("Error", "Invalid quantity")
        return

    data = tree.item(selected, "values")
    order = (data[0], data[1], data[2], data[3], qty)
    orders.append(order)
    messagebox.showinfo("Success", f"Order Placed (Qty: {qty})")


def view_orders():
    tree.delete(*tree.get_children())
    for o in orders:
        tree.insert("", "end", values=o)


def show_order_details(event):
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected, "values")
    messagebox.showinfo(
        "Order Details",
        f"Farmer: {values[0]}\nLocation: {values[1]}\nProduct: {values[2]}\nPrice: {values[3]}\nQty: {values[4]}",
    )


# ------------------ HEADER ------------------
header = tk.Label(
    root,
    text="🌿 Smart Local Farmer - Consumer Connect",
    font=("Arial", 20, "bold"),
    bg="#2e7d32",
    fg="white",
    pady=10,
)
header.pack(fill="x")

# ------------------ LEFT PANEL ------------------
left_frame = tk.Frame(root, bg="#c8e6c9", width=300)
left_frame.pack(side="left", fill="y", padx=10, pady=10)

label1 = tk.Label(
    left_frame,
    text="Farmer Registration",
    font=("Arial", 12, "bold"),
    bg="#c8e6c9",
)
label1.pack(pady=5)

entry_name = tk.Entry(left_frame)
entry_name.insert(0, "Farmer Name")
entry_name.pack(pady=5)

entry_location = tk.Entry(left_frame)
entry_location.insert(0, "Location")
entry_location.pack(pady=5)

btn_register = tk.Button(
    left_frame,
    text="Register Farmer",
    bg="#388e3c",
    fg="white",
    command=register_farmer,
)
btn_register.pack(pady=10, fill="x")

label2 = tk.Label(
    left_frame,
    text="Add Product",
    font=("Arial", 12, "bold"),
    bg="#c8e6c9",
)
label2.pack(pady=10)

entry_farmer = tk.Entry(left_frame)
entry_farmer.pack(pady=5)

entry_product = tk.Entry(left_frame)
entry_product.insert(0, "Product Name")
entry_product.pack(pady=5)


def clear_product_placeholder(event):
    if entry_product.get() == "Product Name":
        entry_product.delete(0, tk.END)


entry_product.bind("<FocusIn>", clear_product_placeholder)

entry_price = tk.Entry(left_frame)
entry_price.insert(0, "Price")
entry_price.pack(pady=5)


def clear_price_placeholder(event):
    if entry_price.get() == "Price":
        entry_price.delete(0, tk.END)


entry_price.bind("<FocusIn>", clear_price_placeholder)

entry_qty = tk.Entry(left_frame)
entry_qty.insert(0, "Qty")
entry_qty.pack(pady=5)


def clear_qty_placeholder(event):
    if entry_qty.get() == "Qty":
        entry_qty.delete(0, tk.END)


entry_qty.bind("<FocusIn>", clear_qty_placeholder)

btn_add = tk.Button(
    left_frame, text="Add Product", bg="#2e7d32", fg="white", command=add_product
)
btn_add.pack(pady=5, fill="x")

btn_update = tk.Button(
    left_frame,
    text="Update Product",
    bg="#1565c0",
    fg="white",
    command=update_product,
)
btn_update.pack(pady=5, fill="x")

label3 = tk.Label(
    left_frame,
    text="Update Product",
    font=("Arial", 12, "bold"),
    bg="#c8e6c9",
)
label3.pack(pady=10)

entry_upd_farmer = tk.Entry(left_frame)
entry_upd_farmer.pack(pady=5)

entry_upd_product = tk.Entry(left_frame)
entry_upd_product.pack(pady=5)

entry_upd_price = tk.Entry(left_frame)
entry_upd_price.pack(pady=5)

entry_upd_qty = tk.Entry(left_frame)
entry_upd_qty.pack(pady=5)

# ------------------ RIGHT PANEL ------------------
right_frame = tk.Frame(root, bg="#ffffff")
right_frame.pack(side="right", expand=True, fill="both", padx=10, pady=10)

info_label = tk.Label(
    right_frame,
    text="Products / Orders",
    font=("Arial", 12, "bold"),
    bg="#ffffff",
)
info_label.pack()

columns = ("Farmer", "Location", "Product", "Price", "Qty")
tree = ttk.Treeview(right_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.pack(fill="both", expand=True)

tree.bind("<<TreeviewSelect>>", select_product)
tree.bind("<Double-1>", show_order_details)

btn_frame = tk.Frame(right_frame, bg="#ffffff")
btn_frame.pack(pady=10)

btn_view = tk.Button(
    btn_frame,
    text="View Products",
    bg="#1976d2",
    fg="white",
    command=view_products,
)
btn_view.grid(row=0, column=0, padx=10)

btn_order = tk.Button(
    btn_frame,
    text="Place Order (Qty)",
    bg="#f57c00",
    fg="white",
    command=place_order,
)
btn_order.grid(row=0, column=1, padx=10)

btn_orders = tk.Button(
    btn_frame,
    text="View Orders",
    bg="#6a1b9a",
    fg="white",
    command=view_orders,
)
btn_orders.grid(row=0, column=2, padx=10)

# ------------------ RUN ------------------
root.mainloop()

