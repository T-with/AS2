
class Account:
    def __init__(self,account_id,user_id):
        self.account_id = account_id
        self.user_id = user_id
        self.balance = 0.0

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Sorry your must deposit a right money")
        self.balance +=amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("you must drow a right number")
        if self.balance < amount:
            raise ValueError("Sorry, your account money was not enough")
        self.balance -= amount

    def get_balance(self):
        return self.balance

    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, value):
        self._balance = value
    
    def accrue(self, current_date):
        pass
