from datetime import timedelta
from .credit_account import CreditAccount

class CreditCard(CreditAccount):
    def __init__(self, account_id="", user_id="", credit_limit=10000):
        super().__init__(account_id, user_id, credit_limit)
        self._annual_rate = 0.20
        self._billing_cycle = 31
        self._grace_period = 21
        self.interest_applied = False

    @property
    def annual_rate(self):
        return self._annual_rate

    @property
    def billing_cycle(self):
        return self._billing_cycle

    @property
    def grace_period(self):
        return self._grace_period

    def accrue(self, current_date):
        if self.billing_start is None:
            return
        daily_rate = self._annual_rate / 365
        interest_apply_date = self.billing_start + timedelta(days=self._billing_cycle + self._grace_period)
        if current_date > interest_apply_date and not self.interest_applied:
            total_interest = 0
            for txn in self.transactions:
                if txn.source == self and txn.amount > 0:
                    days_elapsed = (current_date - txn.date).days 
                    interest = txn.amount * ((1 + daily_rate) ** days_elapsed - 1)
                    total_interest += interest
            self._balance += total_interest
            self.interest_applied = True
        elif self.interest_applied and self._balance > 0:
            self._balance += self._balance * daily_rate