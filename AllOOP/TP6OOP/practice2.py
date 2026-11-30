# ========== Practice 2 ==========
class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = 0
        if quantity < 0:
            print("Error: Initial quantity cannot be negative. Set to 0.")
        else:
            self.__quantity = quantity

    # Getters
    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    # Add stock
    def add_stock(self, quantity):
        if quantity <= 0:
            print("Error: Quantity to add must be positive.")
        else:
            self.__quantity += quantity

    # Remove stock
    def remove_stock(self, quantity):
        if quantity <= 0:
            print("Error: Quantity to rmove must be positive.")
        elif quantity > self.__quantity:
            print(f"Error: Cannot remove {quantity}. Only {self.__quantity} in stock.")
        else:
            self.__quantity -= quantity

    # Total value = price x quantity
    def total_value(self):
        return self.__price * self.__quantity

    def display_info(self):
        print(f"Product : {self.__name}")
        print(f"Price : {self.__price}")
        print(f"Quantity : {self.__quantity}")
        print(f"Total Inventory Value : {self.total_value()}")

# Create at least three products
p1 = Product("Laptop", 800, 5)
p2 = Product("Mouse", 15, 40)
p3 = Product("Keyboard", 50, 20)

# Expected output (first product)
p1.display_info()
print()

# Test stock operations on the laptop
p1.add_stock(3)
print("After adding 3:", p1.get_quantity())          # 8

p1.remove_stock(2)
print("After removing 2:", p1.get_quantity())        # 6

p1.remove_stock(10)                                  # rejected: not enough stock
print("After invalid removal:", p1.get_quantity())   # still 6

p1.add_stock(-4)                                     # rejected: negative
print("After invalid add:", p1.get_quantity())       # still 6
print()

# Display the other products
p2.display_info()
print()
p3.display_info()