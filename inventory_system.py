import tkinter as tk
from tkinter import ttk, messagebox

from product import Product
from inventory import Inventory
from database import Database


class InventorySystem:
    """Controls the eyewear inventory application."""

    def __init__(self, root):
        self.inventory = Inventory()
        self.database = Database()
        self.root = root

        self.root.title("SEE Optical Inventory Management System")
        self.root.geometry("850x600")

        heading = tk.Label(
            root,
            text="SEE Optical Inventory",
            font=("Arial", 22, "bold")
        )
        heading.pack(pady=20)

        subtitle = tk.Label(
            root,
            text="Manage Eyeglasses, Sunglasses, and Reading Glasses"
        )
        subtitle.pack()

        form_frame = ttk.LabelFrame(
            root, text="Product Information", padding=15
        )
        form_frame.pack(padx=20, pady=20, fill="x")

        ttk.Label(form_frame, text="Product ID:").grid(row=0, column=0)
        self.id_entry = ttk.Entry(form_frame)
        self.id_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Product Name:").grid(row=0, column=2)
        self.name_entry = ttk.Entry(form_frame)
        self.name_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Category:").grid(row=1, column=0)
        self.category_entry = ttk.Entry(form_frame)
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Price:").grid(row=1, column=2)
        self.price_entry = ttk.Entry(form_frame)
        self.price_entry.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Quantity:").grid(row=2, column=0)
        self.quantity_entry = ttk.Entry(form_frame)
        self.quantity_entry.grid(row=2, column=1, padx=5, pady=5)

        inventory_frame = ttk.LabelFrame(
            root, text="Current Inventory", padding=15
        )
        inventory_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.inventory_table = ttk.Treeview(
            inventory_frame,
            columns=("ID", "Name", "Category", "Price", "Quantity"),
            show="headings"
        )

        for column in ("ID", "Name", "Category", "Price", "Quantity"):
            self.inventory_table.heading(column, text=column)
            self.inventory_table.column(column, width=130)

        self.inventory_table.pack(fill="both", expand=True)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=10)

        add_button = ttk.Button(
            button_frame,
            text="Add Product",
            command=self.add_product
        )
        add_button.grid(row=0, column=0, padx=5)

        remove_button = ttk.Button(
            button_frame,
            text="Remove Product",
            command=self.remove_product
        )
        remove_button.grid(row=0, column=1, padx=5)

        search_button = ttk.Button(
            button_frame,
            text="Search Product",
            command=self.search_product
        )
        search_button.grid(row=0, column=2, padx=5)

        low_stock_button = ttk.Button(
            button_frame,
            text="Check Low Stock",
            command=self.show_low_stock
        )
        low_stock_button.grid(row=0, column=3, padx=5)
        update_button = ttk.Button(
            button_frame,
            text="Update Product",
            command=self.update_product
        )
        update_button.grid(row=0, column=4, padx=5)
        self.load_inventory()

    def add_product(self):
        try:
            product_id = int(self.id_entry.get())
            name = self.name_entry.get().strip()
            category = self.category_entry.get().strip()
            price = float(self.price_entry.get())
            quantity = int(self.quantity_entry.get())

            if not name or not category:
                messagebox.showerror(
                    "Error",
                    "Please enter a product name and category."
                )
                return

            if price < 0 or quantity < 0:
                messagebox.showerror(
                    "Error",
                    "Price and quantity cannot be negative."
                )
                return

            if self.inventory.search_product(product_id):
                messagebox.showerror(
                    "Error",
                    "That product ID already exists."
                )
                return

            product = Product(
                product_id, name, category, price, quantity
            )

            self.inventory.add_product(product)
            self.database.add_product(product)

            self.inventory_table.insert(
                "",
                "end",
                values=(
                    product_id,
                    name,
                    category,
                    f"${price:.2f}",
                    quantity
                )
            )

            self.id_entry.delete(0, tk.END)
            self.name_entry.delete(0, tk.END)
            self.category_entry.delete(0, tk.END)
            self.price_entry.delete(0, tk.END)
            self.quantity_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                "Product added successfully!"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid ID, price, and quantity."
            )
    def remove_product(self):
        selected = self.inventory_table.selection()

        if not selected:
            messagebox.showwarning(
                "Select Product",
                "Please select a product to remove."
            )
            return

        item = selected[0]
        product_id = int(
            self.inventory_table.item(item, "values")[0]
        )

        self.inventory.remove_product(product_id)
        self.database.remove_product(product_id)
        self.inventory_table.delete(item)

        messagebox.showinfo(
            "Success",
            "Product removed successfully!"
        )

    def search_product(self):
        try:
            product_id = int(self.id_entry.get())
            product = self.inventory.search_product(product_id)

            if product:
                messagebox.showinfo(
                    "Product Found",
                    product.display_product()
                )
            else:
                messagebox.showinfo(
                    "Search",
                    "Product not found."
                )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid Product ID in the Product ID field."
            )

    def show_low_stock(self):
        low_stock_products = [
            product for product in self.inventory.products
            if product.quantity <= 5
        ]

        if low_stock_products:
            message = "\n".join(
                f"{product.name}: {product.quantity} remaining"
                for product in low_stock_products
            )
            messagebox.showwarning("Low Stock Products", message)
        else:
            messagebox.showinfo(
                "Inventory Status",
                "There are no low-stock products."
            )
    def update_product(self):
        selected = self.inventory_table.selection()

        if not selected:
            messagebox.showwarning(
                "Select Product",
                "Please select a product to update."
            )
            return

        item = selected[0]
        values = self.inventory_table.item(item, "values")
        product_id = int(values[0])

        product = self.inventory.search_product(product_id)

        if product:
            try:
                price = float(self.price_entry.get())
                quantity = int(self.quantity_entry.get())

                if price < 0 or quantity < 0:
                    messagebox.showerror(
                        "Invalid Input",
                        "Price and quantity cannot be negative."
                    )
                    return

                product.update_price(price)
                product.update_quantity(quantity)
                self.database.update_product(product)

                self.inventory_table.item(
                    item,
                    values=(
                        product.product_id,
                        product.name,
                        product.category,
                        f"${price:.2f}",
                        quantity
                    )
                )

                messagebox.showinfo(
                    "Success",
                    "Product updated successfully!"
                )

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Enter a valid price and quantity."
                )

    def load_inventory(self):
        saved_products = self.database.get_all_products()

        for product_data in saved_products:
            product = Product(*product_data)

            self.inventory.add_product(product)

            self.inventory_table.insert(
                "",
                "end",
                values=(
                    product.product_id,
                    product.name,
                    product.category,
                    f"${product.price:.2f}",
                    product.quantity
                )
            )



if __name__ == "__main__":
    window = tk.Tk()
    app = InventorySystem(window)
    window.mainloop()
