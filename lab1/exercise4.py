print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class ShoppingCart:
    def __init__(self):
        self.products = []
    def add_product(self, name, price):
        self.products.append([name, price])
        print(name, "added to cart.")
    def remove_product(self, name):
        for product in self.products:
            if product[0] == name:
                self.products.remove(product)
                print(name, "removed from cart.")
                return
        print(name, "not found.")
    def display_products(self):
        if len(self.products) == 0:
            print("Cart is empty.")
        else:
            print("Products in Cart:")
            for product in self.products:
                print(product[0], "-", product[1])
    def total_price(self):
        total = 0
        for product in self.products:
            total = total + product[1]
        print("Total Price =", total)
cart = ShoppingCart()
cart.add_product("Laptop", 50000)
cart.add_product("Mouse", 700)
cart.add_product("Keyboard", 1500)
print()
cart.display_products()
print()
cart.total_price()
print()
cart.remove_product("Mouse")
print()
cart.display_products()
print()
cart.total_price()