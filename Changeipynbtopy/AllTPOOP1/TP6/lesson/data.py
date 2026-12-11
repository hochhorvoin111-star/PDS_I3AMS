""" Data Validtion and Exceptions """
def set_age(self, new_age):
    if new_age < 0:
        raise ValueError(
            "Age must be positive"
        )
    self.__age = new_age