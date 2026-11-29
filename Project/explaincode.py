"""age = int(input("Enter your age: "))
print("You are", age)
"""""


try:
    age = int(input("Enter your age: "))
    print("You are", age)
except ValueError:
    print("Please enter numbers only.")