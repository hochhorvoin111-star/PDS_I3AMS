# =========== Practice 3 ==========
class Rectangle:
    def __init__(self, length, width):
        self.__length = 1                # safe defaults
        self.__width = 1
        self.set_length(length)          # validate through the setters
        self.set_width(width)

    # Getters
    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    # Setters with validation
    def set_length(self, length):
        if length <= 0:
            print("Error: Length must be positive.")
        else:
            self.__length = length

    def set_width(self, width):
        if width <= 0:
            print("Error: Width must be positive.")
        else:
            self.__width = width

    # A = L x W
    def area(self):
        return self.__length * self.__width

    # P = 2(L + W)
    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return (f"Length : {self.__length}\n"
                f"Width : {self.__width}\n"
                f"Area : {self.area()}\n"
                f"Perimeter : {self.perimeter()}")

# Expected output
r1 = Rectangle(10, 5)
print(r1)
print()

# Test validation
r1.set_length(-3)                        # rejected
print("Length after invalid update:", r1.get_length())     # still 10
r1.set_width(0)                          # rejected
print("Width after invalid update:", r1.get_width())     # still 5

r1.set_length(12)                        # accepted
r1.set_width(6)                          # accepted
print()
print(r1)

# Invalid values at creation
print()
r2 = Rectangle(-4, 7)
print(r2)                                # Length rejected, falls back to 1