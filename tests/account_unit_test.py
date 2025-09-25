import pytest
from banking_system import Account

def test_account_creation():
    acc = Account("acc1", "user1")
    assert acc.balance == 0

def test_account_deposit():
    acc = Account("acc1", "user1") 
    acc.deposit(100)
    assert acc.balance == 100