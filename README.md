# Simple Banking System

In this assignment, you will be doing some component design and some test-driven development. First thing's first, you need to get set up.

## Setup and Running Tests

Begin by [duplicating this repository privately](https://docs.github.com/en/repositories/creating-and-managing-repositories/duplicating-a-repository), adding the teaching staff as contributors, and cloning the repo to your local machine.

Note: these commands should be run with python version 3. On some systems, that means using `python3` and `pip3` instead of `python` and `pip`. You can check what version `python` refers to by running `python --version`.

Now, create a virtual environment and activate it:

```
$ python -m venv .venv
$ source .venv/bin/activate
$ pip install -e .
$ python -m pytest
```

The tests will initially fail catastrophically. While you are in this virtual environment, you can edit the code and run tests at will.

If you wish to exit the virtual environment, simply run:

```
$ deactivate
```

See the [pytest documentation](https://docs.pytest.org/en/7.1.x/contents.html) if you need something more than bare invocations.

## Functional Requirements

Here are some requirements for part of a simple banking system:

A - Transactions:

1. Users can move money from an account belonging to them.
2. Users can move money to another of their own accounts, another user's account, or to a payee who isn't a user of our bank (i.e., an external account).

B - Chequing and Savings Accounts:

1. Users can deposit money.
2. Users can withdraw money.
3. Users cannot withdraw more money than exists in their account.
4. Chequing Accounts do not accrue any interest.
5. Savings Accounts accrue 3.00% interest daily, and the earned interest is compounded monthly.

C - Credit Cards and Lines of Credit:

1. Users can make purchases with a credit card or withdraw from their line of credit as long as they are within their credit limit.
2. Users can pay off the balance of a credit card or line of credit to return their balance to 0.
3. Users can over-pay a credit card up to the credit limit: if your limit is \$X, you can have a balance of -\$X. If a user has a negative balance, it is added to their credit limit.
4. Credit cards have a one-month billing cycle starting on the first of each month.
5. Credit cards incur 20.00%/365 daily interest on each purchase. Interest is computed from the date of the transaction, but is not applied to the balance if the transaction was paid off within the current 31-day billing cycle + a 21 day grace period. So a purchase made in September will have its interest applied to the credit card balance only if it is not paid off by October 21.
6. Lines of credit incur 10.00%/365 daily interest on each purchase, applied immediately. If on September 1 the balance is 0 and a purchase is made, on September 2nd an interest charge will be added to the balance.

D - External Accounts:

1. Identified by a globally unique account number


You can find an incomplete implementation of a Transaction class in `src/banking_system/transaction.py` and an associated test in `tests/transaction_test.py`. There is also sample code showing how the banking system would be used in `src/banking_system/__init__.py`. These may provide some hints for your solutions to the following assignments.


## Part 1: Component Design (50 points)

In part 1, you will draw a class hierarchy for the requirements above, and write a one-page discussion of your design.

You can use any diagramming tool you prefer to draw the class hierarchy. I recommend [excalidraw](https://excalidraw.com).
Each class should be represented as a box with a title at the top, followed by its public data members and methods.
Draw your base classes to the left or above their subclasses, and draw solid arrows from subclasses to their base classes. If a class references another without inheriting from it, use a dashed arrow. You can see an example in `abstract_factory_example.pdf`.

Your writeup should use the terms and concepts presented in the materials and discussed in class, such as SOLID, design patterns, and the OOP principles. Remember KISS and YAGNI. It should be one page or shorter. It may be in point-form as long as it is written in coherent and grammatical English.
You do not need to justify the primitive types you use to represent basic things like money, interest rates, or identifiers. Focus instead on the structure of your design.

Here are some examples of discussion points:
 - "These data members are necessary to satisfy requirements B1-3."
 - "Making classes X and Y inherit from Z enables polymorphism in test T"
 - "If class X does not inherit from class Y, functionality for requirement C2 would have to be repeated"
 - "I applied design pattern Z with classes W, X, and Y because it makes test T easier to write"
 - "Having X not inherit from Y may lead to some code duplication, but it keeps the hierarchy cleaner"

### Deliverables

Please submit on [CourSys](https://coursys.sfu.ca/2025fa-cmpt-276-d3/+a2/):
* a PDF of the class diagram you drew
* a PDF of the writeup justifying your design (at most 1 page, bullet points are fine)


## Part 2: Test-Driven Development (50 points + 20 bonus)

In part 2, you will implement some of your design using red-green-refactor.

There are two integration tests in `tests/credit_test.py`. Following your design in part 1, implement the classes necessary to make at least one of those tests pass. You will receive bonus points if both pass. You are free to make _reasonable_ changes to the integration tests in order to add your code. Ask if you are unsure what qualifies as reasonable.

Create a branch in your clone named `tdd`. You will be assessed on your adherence to your design in part 1, and the red-green-refactor process as you implement. Every commit message on this branch must begin with either `[red]`, `[grn]`, or `[rfc]`, and commits must cycle through these stages (i.e., a `[red]` commit, then a `[grn]` commit, then a `[rfc]` commit). We will check to ensure tests fail in every `[red]` commit, all unit tests (i.e., not `credit_test.py`) pass in every `[grn]` commit, and that no new functionality is added in `[rfc]` commits. There should be only one commit in a stage before moving to the next. If you wish to make multiple commits in the same stage, [squash](https://stackoverflow.com/a/5201642) them into one before pushing to your remote. Create additional test files in `tests` to hold unit tests for new classes. You should not put unit tests in `tests/credit_test.py`, but you are welcome to add new integration tests there.

Your final solution should be some subset of the class diagram you drew in part 1.

Recall that in red-green-refactor, you write failing unit tests to cover requirements (red), write minimal code to make the unit tests pass (green), and then go back to improve the code (refactor).


### Deliverables

Please submit on [CourSys](https://coursys.sfu.ca/2025fa-cmpt-276-d3/+a2/):
* a URL to your remote github repo








