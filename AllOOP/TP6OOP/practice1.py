# ========== Practice1 ===========

class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = salary          # safe default
        self.set_salary(salary)         # validate through the setter

    # Getter
    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    # Setter with validation
    def set_salary(self, salary):
        if salary < 0:
            print("Error: Salary cannot be negative.")
        else:
            self.__salary = salary

    def display_info(self):
        print(f"Employee Name: {self.__name}")
        print(f"Position : {self.__position}")
        print(f"Salary : {self.__salary}")

    def __str__(self):
        return (f"Employee Name: {self.__name}\n"
                f"Position : {self.__position}\n"
                f"Salary : {self.__salary}")

# Create at least three employees
e1 = Employee("Visal", "Lecturer", 800)
e2 = Employee("Dara", "Developer", 1000)
e3 = Employee("Sokha", "Disigner", 900)

# Display using display_info()
e1.display_info()
print()
e2.display_info()
print()

# Display using__str__()
print(e3)

# Test salary validation
print()
e1.set_salary(-500)            # reject
print("Salary after invalid update:", e1.get_salary())   # still 800
e1.set_salary(850)
print("Salary after valid update:", e1.get_salary())     # 850
