from .credit_account import CreditAccount

class LineOfCredit(CreditAccount):
    def __init__(self, account_id="", user_id="", credit_limit=10000):
        super().__init__(account_id, user_id, credit_limit)
        self._annual_rate = 0.10
    
    @property
    def annual_rate(self):
        return self._annual_rate
    
    
    def accrue(self, current_date):
        daily_rate = self._annual_rate / 365
        if self._balance > 0:
            self._balance += self._balance * daily_rate