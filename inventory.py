
class Inventory:
    """Manages all eyewear products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} was added to inventory.")

    def remove_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                self.products.remove(product)
                print("Product removed successfully.")
                return
        print("Product not found.")

    def search_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def view_inventory(self):
        if not self.products:
            print("Inventory is empty.")
        else:
            for product in self.products:
                print(product.display_product())
                print("--------------------")

    def check_low_stock(self):
        for product in self.products:
            if product.quantity <= 5:
                print(f"Low stock: {product.name}")
