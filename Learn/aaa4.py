# create a Account class, attributes -> account_number, total_balance. : methods-> deposit(amount): add total and amount, view-> print out the information(account_number, balance), withdraw(amount)->amount is less than totoal amount, if yes then subtract and change the total amount
# create 3 objects

class Account:

  def __init__(self,account_number,total_balance):
    self.account_number = account_number
    self.total_balance = total_balance

  def deposit(self,amount):
      self.total_balance += amount




