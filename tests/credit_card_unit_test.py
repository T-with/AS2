import pytest
from datetime import date, timedelta
from banking_system.credit_card import CreditCard
from banking_system.transaction import Transaction
from banking_system.external_account import ExternalAccount

def test_credit_card_no_interest_in_grace():
    credit_card = CreditCard()
    external = ExternalAccount()
    dt = date(2025, 9, 1)
    txn = Transaction(credit_card, external, 1000, dt)
    txn.apply()
    current_date = dt
    for _ in range(31 + 21):
        current_date += timedelta(days=1)
        credit_card.accrue(current_date)
    assert credit_card.balance == 1000 