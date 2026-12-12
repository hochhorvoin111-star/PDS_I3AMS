""" Example: Animal Sounds """
class Animal: 
    def sound(self):
        return "Animal Sounds"

class Dog(Animal):
    def sound(self):
        return "Woof Woof"

class Cat(Animal):
    def sound(self):
        return "Meow meow"

def make_sound(animal):
    return animal.sound()

animals = [Dog(), Cat(), Animal()]

for animal in animals:
    print(make_sound(animal))
