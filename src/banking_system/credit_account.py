from .account import Account


class CreditAccount(Account):
    def __init__(self, account_id, user_id, credit_limit):
        super().__init__(account_id, user_id)
        self.credit_limit = credit_limit
        self.transactions = []
        self.billing_start = None
    
    def make_purchase(self, amount):
        if amount <= 0:
            raise ValueError("Purchase amount must be positive")
        if self._balance + amount > self.credit_limit:
            raise ValueError("Credit limit exceeded")
        self._balance += amount
    
    def pay_balance(self, amount):
        if amount <= 0:
            raise ValueError("Payment amount must be positive")
        self._balance -= amount
        if self._balance < -self.credit_limit:
            self._balance = -self.credit_limit
    
    def withdraw(self, amount):
        self.make_purchase(amount)
    
    def deposit(self, amount):
        self.pay_balance(amount)
    
    def accrue(self, current_date):
        pass