class Bank:
    def __init__(self,acc_no,name,acc_type):
        self.acc_no=acc_no
        self.name=name
        self.acc_type=acc_type
        self.balance=0
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
        else:
            print("Insufficient balance")
    def display(self):
        print("\n Account details")
        print("\nAccount Number:",self.acc_no)
        print("\nName:",self.name)
        print("\n Account Type:",self.acc_type)
        print("\nBalance:",self.balance)
acc_no=int(input("\nEnter Account Number:"))
name=input("\nEnter Name:")
acc_type=input("\nEnter Account type:")

b=Bank(acc_no,name,acc_type)
b.display()
d=float(input("\n Enter amount to deposit:"))
b.deposit(d)
print("\n Balance:",b.balance)
w=float(input("\nEnter amount to withdraw:"))
b.withdraw(w)
print("\n Balance:",b.balance)
b.display()
