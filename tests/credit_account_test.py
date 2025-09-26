import pytest
from datetime import date, timedelta
from banking_system.credit_card import CreditCard
from banking_system.line_of_credit import LineOfCredit
from banking_system.transaction import Transaction
from banking_system.external_account import ExternalAccount

def test_credit_card_no_interest_in_grace_period():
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

def test_credit_card_interest_after_grace():
    credit_card = CreditCard()
    external = ExternalAccount()
    dt = date(2025, 9, 1)
    txn = Transaction(credit_card, external, 1000, dt)
    txn.apply()
    current_date = dt + timedelta(days=31 + 21 + 1)
    credit_card.accrue(current_date)
    daily_rate = credit_card.annual_rate / 365
    expected = 1000 * ((1 + daily_rate) ** (31 + 21 + 1)) 
    assert credit_card.balance == pytest.approx(expected)

def test_line_of_credit_immediate_interest():
    line_of_credit = LineOfCredit()
    external = ExternalAccount()
    dt = date(2025, 9, 1)
    txn = Transaction(line_of_credit, external, 1000, dt)
    txn.apply()
    current_date = dt + timedelta(days=1)
    line_of_credit.accrue(current_date)
    daily_rate = line_of_credit.annual_rate / 365
    assert line_of_credit.balance == pytest.approx(1000 * (1 + daily_rate))