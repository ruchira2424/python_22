class bankaccount:
    ROI=10.5

    def __init__(self,name,amount):
        self.name=name
        self.amount=amount

    def display(self):
        print(f"the name of account holder is {self.name} and current balance is {self.amount}")

    def deposit(self,add_amt):
        self.amount+=add_amt
        print(f"after depositing amount balance is {self.amount}")

    def withdraw (self,withdraw_amt):
        if withdraw_amt>self.amount:
            print("insufficient balance ")
        elif withdraw_amt<=0:
            print("invalid amount")
        else:
            self.amount -=withdraw_amt
            print(f"after withdrawing the balance is {self.amount}")
    
    def calculate_interest(self):
        interest=(self.amount *bankaccount.ROI)/100
        return interest
    

acct1=bankaccount("ruchira",5000)
acct2=bankaccount("alice",10000)

acct1.display()
acct2.display()

acct1.deposit(2000)
acct2.withdraw(5000)
