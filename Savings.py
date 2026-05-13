from Account import Account

class Savings(Account):
    def __init__(self, owner, balance=0, interest_rate=0.02, withdrawal_limit=100):
       super().__init__(owner, balance)
       self.interest_rate = interest_rate
       self.withdrawal_limit = withdrawal_limit


    def apply_interest(self):
       interest = self.get_balance() * self.interest_rate
       self.deposit(interest)
       print(f"Interest of ${interest} applied. New balance is ${self.get_balance()}")


    def withdraw(self, amount):
        if amount < self.withdrawal_limit:
            if 0 < amount <= self.get_balance():
                print(f"Withdrew ${amount}. Remaining balance is ${self.get_balance()} )")
                self.set_balance(float(amount))
            else:
                print("Insufficient funds")
        else:
            print("Withdrawal limit reached")

print("___Savings Account___")
savings = Savings("Chedu", 30000)
savings.deposit(250)
savings.withdraw(100)
savings.apply_interest()
