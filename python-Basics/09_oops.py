class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def show(self):
        print(f"{self.owner}'s balance:$ {self.balance:.2f}")
account=BankAccount("Asha",1000)
account.show()