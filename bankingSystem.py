class Account:
    ##init constructor method  automatic intial properties variabe
    def __init__(self,account_number, account_holder, balance):
        #self connect object with class object and method
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance

#add money to bank
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New Balance is{self.__balance}")
        else:
            print("Deposit amount must be positive")

    #withdraw the money from the account
    def withdraw(self, amount):
        if amount <= self.__balance and amount >0:
            self.__balance -= amount
            print(f'{amount} withdraw')
        else:
            print("Insufficient funds")

    #display method to display the acount details
    def display(self):
        print(f'Account Number: {self.account_number}, Balance {self.__balance}')

class SavingAccount(Account):
    def __init__(self, account_number, account_holder, balance, interest_rate):
        #Fetch the object value of above parent class
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    ##add_interest -> add the interest saving account

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"interest added: {interest}. New balance: {self.__balance}")

    #Polymorphism
    def display(self):
       print(f"Saving Account Number: {self.account_number}, Balance: {self.__balance}, Interset_rate: {self.interest_rate} ")

class CurrentAccount(Account):
    def __init__(self, account_number, account_holder, balance, overdraft_limit):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

##polymorphism: withdraw the money  from the acount
    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit and amount > 0:
            self.balance -= amount
            print(f"{amount} withdraw. New balance: {self.__balance}")
        else:
            print("Overdraft limit exceeded")


#object
acc1 = Account('AC123', 'Priya Bhatia', 100000)
acc2 = Account('AC145', 'Lalita Kumar', 10000 )
sal = SavingAccount("SA123", "Riya Sharma", 300000, 2)

# print(acc1.balance)
# acc1.deposit(50000)
# print(acc1.balance)

# print(acc2.balance)
# acc2.deposit(20000)
# acc2.withdraw(5000)
# acc2.display()
# print(acc2)

# print(sal.balance)
# sal.withdraw(15000)
# sal.deposit(20000)
# sal.display()

cal = CurrentAccount('CA123', 'Peerat', 500000, 200000)
cal.withdraw(800000)

