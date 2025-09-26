class Transaction:
    def __init__(self, src, dst, amount, date):
        self._src = src
        self._dst = dst
        self._amount = amount
        self._date = date
    
    def apply(self):
        # Withdraw from source
        if self._src and hasattr(self._src, 'withdraw'):
            self._src.withdraw(self._amount)
        
        # Deposit to destination
        if self._dst:
            if hasattr(self._dst, 'deposit'):
                self._dst.deposit(self._amount)
            elif hasattr(self._dst, 'receive_transfer'):
                self._dst.receive_transfer(self._amount)
        
        # Track transaction in accounts
        if self._src and hasattr(self._src, 'transactions'):
            self._src.transactions.append(self)
        if self._dst and hasattr(self._dst, 'transactions'):
            self._dst.transactions.append(self)
        
        # Set billing start for credit accounts
        if self._src and hasattr(self._src, 'billing_start') and self._src.billing_start is None:
            self._src.billing_start = self._date.replace(day=1)
        if self._dst and hasattr(self._dst, 'billing_start') and self._dst.billing_start is None:
            self._dst.billing_start = self._date.replace(day=1)
    
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self, value):
        raise AttributeError("can't set attribute")
    
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, value):
        raise AttributeError("can't set attribute")
    
    @property
    def source(self):
        return self._src
    
    @property
    def destination(self):
        return self._dst