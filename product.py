
class Product:
    """Stores information about an eyewear product."""

    def __init__(self, product_id, name, category, price, quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def update_price(self, new_price):
        self.price = new_price

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity

    def display_product(self):
        return (
            f"Product ID: {self.product_id}\n"
            f"Name: {self.name}\n"
            f"Category: {self.category}\n"
            f"Price: ${self.price:.2f}\n"
            f"Quantity: {self.quantity}"
        )
