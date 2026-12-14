""" Practice 2: Banking System """

from abc import ABC, abstractmethod

class BankAccount(ABC):

    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    def withdraw(self, amount):
        pass

class SavingAccount(BankAccount):

    def __init__(self, amount):
        self.amount = amount


