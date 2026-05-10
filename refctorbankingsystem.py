from abc import ABC , abstractmethod

#Decorator___________________________
def transaction_logger(func):
    def wrapper(self, amount):
        print(f'[LOG] {func.__name__.upper()} of {amount} initiated')
        result = func(self, amount) 
        return result
    return wrapper

#Abstract Class______________________
class Account(ABC):
    def __init__(self,account_number, account_holder, balance):
        #self connect object with class object and method
        self.account_number = account_number
        self.account_holder = account_holder
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited {amount}. New Balance is{self._balance}")
        else:
            print("Deposit amount must be positive")
    
    @staticmethod
    def withdraw(self, amount):
        pass
    
    @staticmethod
    def display(self):
        pass

    #Loan Application___________________________
class LoanApplication:
        def apply_loan(self, amount):
            print(f'Loan of {amount} approved for {self.account_holder}')


    #Saving Acount_______________________________
class Saving(Account):
    def __init__(self,account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate
    
    @transaction_logger
    def withdraw(self, amount):
        if amount <= 0:
         print("Invalid amount")
        elif amount > self._balance:
            print("Insufficient balance")
        else:
            self._balance -= amount
            print(f"{amount} withdrawn. New balance: {self._balance}")

    def calculate_interest(self):
        interest = (self._balance * self.interest_rate) / 100
        print(f"Interest: {interest}")

    def display(self):
       print(f"Saving Account Number: {self.account_number}, Balance: {self._balance}, Interset_rate: {self.interest_rate} ")

 #Current Account___________________
class CurrentAccount(Account):
    def __init__(self, account_number, account_holder, balance, overdraft_limit):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

#polymorphism: withdraw the money  from the account__________
    @transaction_logger
    def withdraw(self, amount):
        if amount <= self._balance + self.overdraft_limit and amount > 0:
            self._balance -= amount
            print(f"{amount} withdraw. New balance: {self._balance}")
        else:
            print("Overdraft limit exceeded")

    def display(self):
       print(f"Saving Account Number: {self.account_number}, Balance: {self._balance},overdraft_limit:{self.overdraft_limit} ")

#Multiple Inheritance_________________________
class PremiumAccount(Saving, LoanApplication):
    def __init__(self, account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance, interest_rate)

    def display(self):
            print(f'[Premium] ACC: {self.account_number}, balance:{self._balance}, Perks Add')

# print("\n --Savings Accont ")
# sa = Saving('SA101', 'Priya Rawat', 500000, 5)
# sa.deposit(100000)
# sa.withdraw(1500)
# sa.calculate_interest()
# sa.display()

# ca = CurrentAccount('CA101', 'Radha Rani', 500000, 100000)
# ca.withdraw(6000000)
# ca.display()


pa = PremiumAccount('PA301', 'Susma', 100000, 0)
pa.apply_loan(10000)
pa.display()

