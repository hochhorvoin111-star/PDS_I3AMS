""" Setter Method """
class Person:
    def __init__(self, name, age):
        self.___name = name
        self.__age = age

    def set_age(self, new_age):
        if new_age < 0:
            raise ValueError("Age must be postivie.")

        self.__age = new_age

p = Person("Jerry", 25)
p.set_age(30)

print(p.get_age())