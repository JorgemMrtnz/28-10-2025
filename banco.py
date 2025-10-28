import random
class Banco:
    def __init__ (self, owner, account_number, balance=0): 
        self.owner = owner
        self.account_number = account_number
        self.balance = balance
        return
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            new_balance = self.balance
            print(f"Deposited: {amount}. New balance: {new_balance}")
            return  
        else:
            return print("Deposit amount must be positive.")
    def withdraw(self, amount):
        new_balance = self.balance - amount
        if 0 < new_balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {new_balance}")
            return 
        else:
            print("Insufficient funds or invalid withdrawal amount.")
            return 



