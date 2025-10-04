# -*- coding: utf-8 -*-
"""
Created on Sat Oct  4 17:25:24 2025

@author: ecama
"""

class Account:
  def __init__(self,client_code, client_name, client_lastname,accountBalance,accountType=['current','savings','investment']):
    self.code = client_code
    self.name = client_name
    self.lastname = client_lastname
    self.accountBalance = accountBalance
    self.accountType = accountType
    self.transactions = []
    

  def __str__(self):
    return f"'Client id:{self.code} - {self.name} {self.lastname}, {self.accountType} account, current balance: {self.accountBalance}"

    
  def  deposit(self, amount):
      new_balance = self.accountBalance + amount
      
      self.accountBalance = new_balance
      
      print(f' Balance has been update, current balance:{self.accountBalance}')

  def  withdraw(self, amount):
      new_balance = self.accountBalance - amount
      
      self.accountBalance = new_balance
      
      print(f' Balance has been update, current balance:{self.accountBalance}')
      

  def getBalance(self):
      print(f' Account {self.code} - current balance:{self.accountBalance}')






#%%


class CurrentAccount(Account):
    def __init__(self, client_code, client_name, client_lastname, accountBalance,accountType=['current','savings','investment'], overdraft_limit=0):
        if accountBalance < overdraft_limit:
            raise Exception('Overdraft is not allowed for this account')
        super().__init__(client_code, client_name, client_lastname, accountBalance, accountType)
        self.overdraft_limit = overdraft_limit   

    def withdraw(self, amount):
        if self.accountBalance - amount < self.overdraft_limit:
            print('Overdraft is not allowed for this account')
        else:
            new_balance = self.accountBalance - amount
            self.accountBalance = new_balance
            print(f'Balance has been updated, current balance:{self.accountBalance}')


#%%

# Test

client_1 = Account(10045, 'Giulio', 'Rossi', 1004.50, 'savings')
print(client_1)

client_1.deposit(200)

client_1.withdraw(50)

client_1.getBalance()


#%%

client_3 = CurrentAccount(10001, 'Marco', 'Matteoli', -50,'savings')

#%%

client_4 = CurrentAccount(10005, 'Marco', 'Stefani', -500, 'investment', overdraft_limit=-1000)

print(client_4)

#%%

client_4.withdraw(5000)

#%%

client_4.withdraw(100)

print(client_4)
