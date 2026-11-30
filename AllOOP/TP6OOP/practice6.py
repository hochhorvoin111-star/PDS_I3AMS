class BankCustomer:
    def __init__(self, name, customer_id, balance=0):
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = 0                 # safe default
        if balance < 0:
            print("Error: Initial balance cannot be negative. Set to 0.")
        else:
            self.__balance = balance

    # Getters
    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    # Deposit
    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return False
        self.__balance += amount
        return True

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print(f"Error: Insufficient funds. Balance is {self.__balance}.")
            return False
        self.__balance -= amount
        return True

    # Transfer to another customer
    def transfer(self, other, amount):
        if other is self or other.get_customer_id() == self.__customer_id:
            print("Error: Cannot transfer to the same account.")
            return False
        if amount <= 0:
            print("Error: Transfer amount must be positive.")
            return False
        if amount > self.__balance:
            print(f"Error: Insufficient funds. Balance is {self.__balance}.")
            return False
        self.__balance -= amount
        other.deposit(amount)
        return True

    def __str__(self):
        return (f"Customer : {self.__name}\n"
                f"Customer ID : {self.__customer_id}\n"
                f"Balance : {self.__balance}")


# Create at least three customers
c1 = BankCustomer("Visal", "C001", 2000)
c2 = BankCustomer("Dara", "C002", 1500)
c3 = BankCustomer("Sna", "C003", 800)

# Expected output
print("========== BANK CUSTOMER SYSTEM ==========")
print()
print(f"Customer : {c1.get_name()}")
print(f"Customer ID : {c1.get_customer_id()}")
print(f"Initial Balance : {c1.get_balance()}")
print()

c1.deposit(500)
print("Deposit : 500")
print(f"New Balance : {c1.get_balance()}")
print()

if c1.transfer(c2, 300):
    print("Transfer : 300")
    print(f"Remaining Balance : {c1.get_balance()}")
print()
print("========== TRANSACTION COMPLETED ==========")
print()

# Test the rules
print("---------- Validation Tests ----------")
c1.deposit(-100)          # rejected: invalid amount
c1.withdraw(5000)         # rejected: insufficient funds
c1.withdraw(200)          # accepted: 2200 -> 2000
c1.transfer(c1, 100)      # rejected: same account
c1.transfer(c3, 0)        # rejected: invalid amount
c1.transfer(c3, 100)      # accepted
print()

# Final state of all customers
print(c1)
print()
print(c2)
print()
print(c3)