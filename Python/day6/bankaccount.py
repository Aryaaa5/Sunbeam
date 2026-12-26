class bankaccount():
    def __init__(self,accno,balance):
        self.accno=accno
        self.balance=balance
    def deposit(self,money):
         self.balance=self.balance+money
         print("Deposited",money)
         print("Total balance",self.balance)
    def withdraw(self,money):
             withdraw=self.balance-money
             print("self balance",withdraw)
    

b1=bankaccount(105,20000)
b1.deposit(1000)
b1.withdraw(1000)


   

   

 
