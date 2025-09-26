class ExternalAccount:
    def __init__(self, account_number=""):
        self.account_number = account_number
    
    def receive_transfer(self, amount):
        if amount <= 0:
            raise ValueError("Transfer amount must be positive")