from .account import Account

class ChequingAccount(Account):
    def __init__(self, account_id="", user_id=""):
        super().__init__(account_id, user_id)
    
    def accrue(self, current_date):
        pass