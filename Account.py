class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance


    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f" deposited {amount} successful. New balance: {self.__balance}")
        else:
            print(f"deposit {amount} failed. New balance: {self.__balance}")


    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f" withdrew {amount} successful. New balance: {self.__balance}")
        else:
            print(f"withdraw {amount} failed. New balance: {self.__balance}")


    def get_balance(self):
        return self.__balance