# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 3 (Bank Account (Updating Attributes))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 11:39 AM

class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance +=amount
        print("balance", self.balance)

a= BankAccount("Raj")
a.deposit(500)
a.deposit(200)