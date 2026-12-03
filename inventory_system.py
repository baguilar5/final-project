
from product import Product
from inventory import Inventory


class InventorySystem:
    """Controls the eyewear inventory application."""

    def __init__(self):
        self.inventory = Inventory()

    def add_new_product(self, product_id, name, category, price, quantity):
        product = Product(product_id, name, category, price, quantity)
        self.inventory.add_product(product)

    def display_inventory(self):
        self.inventory.view_inventory()

    def search_inventory(self, product_id):
        product = self.inventory.search_product(product_id)

        if product:
            print(product.display_product())
        else:
            print("Product not found.")

    def display_low_stock(self):
        self.inventory.check_low_stock()


if __name__ == "__main__":
    store = InventorySystem()

    store.add_new_product(
        1001, "Classic Black Frames", "Eyeglasses", 89.99, 15
    )

    store.add_new_product(
        1002, "Blue Fashion Frames", "Eyeglasses", 109.99, 3
    )

    print("\n--- Current Inventory ---")
    store.display_inventory()

    print("\n--- Low Stock Products ---")
    store.display_low_stock()
