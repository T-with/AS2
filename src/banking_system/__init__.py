from .account import Account
from .chequing_account import ChequingAccount
from .savings_account import SavingsAccount
from .credit_account import CreditAccount
from .credit_card import CreditCard
from .line_of_credit import LineOfCredit
from .external_account import ExternalAccount
from .transaction import Transaction

from datetime import date
from queue import Queue

def bank_management_loop():
    """
    The main loop of the bank management system.
    This code is here for illustrative purposes, and won't actually do anything
    without a lot of effort. Do not spend that effort: follow the instructions
    in README.md instead.
    """

    def fetch_users() -> dict[str,list[Account]]:
        # You can imagine we get a list of our users and their accounts from
        # somewhere
        return {}

    def end_day():
        users = fetch_users()
        for username, accounts in users.items():
            for account in accounts:
                account.accrue()

    # You can imagine there will be a queue of incoming transactions submitted
    # to the bank
    transaction_queue = Queue()

    today = date.today()
    txn = None
    while True:
        if today < date.today():
            end_day()
            today = date.today()

        if not txn:
            txn = transaction_queue.get()

        if txn.date <= today:
            txn.apply()
            txn = None



