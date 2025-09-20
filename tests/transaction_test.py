import pytest
from datetime import date

from banking_system.transaction import Transaction

def test_transaction_is_immutable():
    d = date(year=2025, month=9, day=1)
    txn = Transaction(None, None, 1000, d)
    with pytest.raises(AttributeError):
        txn.amount = 500

    with pytest.raises(AttributeError):
        txn.date = date(year=2026, month=10, day=2)



