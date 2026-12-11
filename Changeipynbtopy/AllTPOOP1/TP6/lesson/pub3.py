# Example:

class Parent:
    def __init__(self):
        self.__secret = "parent"

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__secret = "child"

c = Child()
print(c.__dict__)
# {'_Parent__secret': 'parent', '_Child__secret': 'child'}