class BankAccount:
    
    def __init__(self):
        self.__balance = 10000  

    def deposit(self, amount):
        self.__balance += amount
        print("New Balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("Remaining Balance:", self.__balance)

    def get_balance(self):
        print("Current Balance:", self.__balance)


# Object 
acc1 = BankAccount()
acc1.deposit(2000)
acc1.withdraw(1000)
acc1.get_balance()

# Object 
acc2 = BankAccount()
acc2.deposit(5000)
acc2.withdraw(12000)
acc2.get_balance()