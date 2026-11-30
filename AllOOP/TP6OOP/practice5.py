# ========== Practice 5 ==========
class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__student = []

    # Getters
    def get_course_name(self):
        return self.__course_name

    def get_coruse_code(self):
        return self.__course_code

    def get_students(self):
        return self.__students.copy()    # copy, so outside code can't edit the real list

    # Add a student (no duplicates)
    def add_students(self, name):
        if name in self.__students:
            print(f"Error: {name} is already registered.")
        else:
            self.__students.append(name)

    # Remove a student
    def remove_student(self, name):
        if name in self.__students:
            self.__students.remove(name)
        else:
            print(f"Error: {name} is not registered.")

    # Number of students
    def student_count(self):
        return len(self.__students)

    # Display course info and students
    def display_students(self):
        print(f"Course : {self.__course_name}")
        print(f"Course Code : {self.__course_code}")
        print()
        print("Registered Students :")
        for i, student in enumerate(self.__students, start=1):
            print(f"{1}. {student}")
        print()
        print(f"Total Students : {self.student_count()}")

# Expected output
course = Course("Advanced Programming", "APDS-06")

course.add_student("Visal")
course.add_student("Dara")
course.add_student("Sna")
course.add_student("Lina")
course.add_student("Vanna")

course.display_student()
print()

# Test the rules
course.add_student("Dara")     # rejected: duplicate
course.remove_student("Sna")   # removed
course.remove_student("Bopha") # rejected: not registered
print()
course.display_students()
    