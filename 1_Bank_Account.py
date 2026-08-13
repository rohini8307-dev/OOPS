class BankAccount:
    def __init__(self,accountNumber, holderName, balance):
        self.accountNumber=accountNumber
        self.holderName=holderName
        self.__balance=balance
    def deposit(self,amount):
        if amount<=0:
            print("Amount must be positve")
            return
        self.__balance+=amount
    def withdraw(self,amount):
        if amount<=0:
            print("Amount must be positive")
            return
        if amount>self.get_balance():
            print("Insufficient balance")
            return
        self.__balance-=amount
    def get_balance(self):
        return self.__balance
a=BankAccount(1,"Riyaz",1000)
b=BankAccount(2,"Shyam",2000)
c=BankAccount(3,"Reena",3000)
print("Holder 1")
a.deposit(200)
print(a.get_balance())
a.withdraw(1201)
a.deposit(-200)
