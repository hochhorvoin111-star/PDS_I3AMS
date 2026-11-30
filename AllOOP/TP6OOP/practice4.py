# ========== Practice4 ==========
class MobilePhone:
    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model
        self.__battery = 0
        if 0 <= battery <= 100:
            self.__battery =battery
        else:
            print("Error: Battery must be between 0 and 100. Set to 0.")

    # Getters
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    # Change the battery
    def charge(self, amount):
        if amount <= 0:
            print("Error: Charge amount must be positive.")
        elif self.__battery + amount > 100:
            print(f"Error: Cannot charge {amount}%. Battery would exceed 100%")
        else: 
            self.__battery += amount
            print(f"Charging : {amount}%")
            print(f"New Battery : {self.__battery}%")

    # Use the battery
    def use_battery(self, amount):
        if amount <= 0:
            print("Error: Usage amount must be positive.")
        elif amount > self.__battery:
            print(f"Error: Cannot use {amount}%. Only {self.__battery}% left.")
        else:
            self.__battery -= amount
            print(f"Used : {amount}%")
            print(f"New Battery : {self.__battery}%")

    def __str__(self):
        return (f"Brand : {self.__brand}\n"
                f"Model : {self.__model}\n"
                f"Battery : {self.__battery}%")

# Expceted output
phone = MobilePhone("Samsung", "Galaxy S24", 80)
print(phone)
print()
phone.charge(10)
print()

# Test the rules
phone.charge(20)            # rejected: 90 + 20 > 100
phone.use_battery(30)        # 90 -> 60
phone.use_battery(100)       # rejected: only 60 left
phone.charge(-5)             # rejected: negative
print()

# More phones
phone2 = MobilePhone("Apple", "iPhone 15", 55)
phone3 = MobilePhone("Xiaomi","Redmi Note 13", 30)
print(phone2)
print()
print(phone3)