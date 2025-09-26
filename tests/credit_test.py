"""
These are integration tests: they validate the integration of multiple components.
In this case, the components are the credit card, line of credit, chequing account, external account, and transactions.
A unit test should never contain this much logic or depend on this many classes and behaviours!
"""
import pytest

from datetime import date, timedelta
from banking_system.chequing_account import ChequingAccount
from banking_system.external_account import ExternalAccount
from banking_system.credit_card import CreditCard
from banking_system.line_of_credit import LineOfCredit
from banking_system.transaction import Transaction

def test_credit_card_interest():
    dt1 = date(year=2025, month=9, day=1)
    credit_card = CreditCard(account_id="cc1", user_id="user1", credit_limit=10000)
    chequing = ChequingAccount(account_id="ch1", user_id="user1")
    external = ExternalAccount(account_number="ext1")
    chequing.deposit(1500)

    # spend $1000 first day of the billing cycle
    txn1 = Transaction(credit_card, external, 1000, dt1)
    txn1.apply()

    # move forward one day
    credit_card.accrue(dt1 + timedelta(days=1))
    
    # spend $1001 second day of the billing cycle
    dt2 = date(year=2025, month=9, day=2)
    txn2 = Transaction(credit_card, external, 1001, dt2)
    txn2.apply()

    # balance should not have any interest on it yet
    assert credit_card.balance == 2001

    # Hint: see Python's timedelta class
    days_elapsed = credit_card.billing_cycle + credit_card.grace_period

    # accrue for the rest of the billing cycle + grace period (since we already moved forward one day)
    current_date = dt2
    for _ in range(days_elapsed):
        current_date += timedelta(days=1)
        credit_card.accrue(current_date)


    # grace period has ended, so interest should be applied from purchase date
    daily_rate = credit_card.annual_rate / 365
    txn1_interest = (1 + daily_rate)**(days_elapsed+1)
    txn2_interest = (1 + daily_rate)**days_elapsed # txn2 accrued for one day less

    assert credit_card.balance == pytest.approx(1000*txn1_interest + 1001*txn2_interest)

    # we now pay off all of txn1, but txn2 still accrues interest
    dt3 = date(year=2025, month=10, day=23)
    txn3 = Transaction(chequing, credit_card, 1500, dt3)
    txn3.apply()

    # move forward one day
    credit_card.accrue(dt3 + timedelta(days=1))

    expected_balance = (1000*txn1_interest + 1001*txn2_interest - 1500)*(1+daily_rate)
    assert credit_card.balance == pytest.approx(expected_balance)


def test_line_of_credit_interest():
    line_of_credit = LineOfCredit()
    chequing = ChequingAccount()
    external = ExternalAccount()

    chequing.deposit(500)

    # spend $1000
    dt = date(year=2025, month=9, day=1)
    txn = Transaction(line_of_credit, external, 1000, dt)
    txn.apply()

    # move forward one day
    line_of_credit.accrue(dt + timedelta(days=1))

    # interest is immediately applied
    daily_rate = line_of_credit.annual_rate / 365
    assert line_of_credit._balance == pytest.approx(1000*(1+daily_rate))
    balance_day1 = line_of_credit.balance

    dt2 = date(year=2025, month=9, day=2)
    txn2 = Transaction(chequing, line_of_credit, 500, dt2)
    txn2.apply()

    # move
    # forward one day
    line_of_credit.accrue(dt + timedelta(days=1))

    assert line_of_credit.balance == pytest.approx((balance_day1 - 500)*(1+daily_rate))
    
