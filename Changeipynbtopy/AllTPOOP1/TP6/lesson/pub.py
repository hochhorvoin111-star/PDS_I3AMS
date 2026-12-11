"""
Example:
"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

p = Person("Jerry", 25)

print(p.name)
# print(p.__age)     # AtrributeError