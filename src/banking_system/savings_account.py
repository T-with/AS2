from .account import Account

class SavingsAccount(Account):
    def __init__(self, account_id, user_id):
        super().__init__(account_id, user_id)
        self.daily_interest_rate = 0.03 / 365
        self.last_compound_date = None

    def accrue(self, current_date):
        if self.last_compound_date is None:
            self.last_compound_date = current_date
            return
        days_elapsed = (current_date - self.last_compound_date).days
        if days_elapsed > 0:
            interest = self.balance * self.daily_interest_rate * days_elapsed
            self.balance += interest
            if current_date.day == 1:
                self.last_compound_date = current_date