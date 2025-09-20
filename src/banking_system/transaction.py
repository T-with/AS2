
class Transaction:
    _amount: int
    _date: object
    # accounts
    _src: object
    _dst: object

    def __init__(self, src, dst, amount, date):
        self._src = src
        self._dst = dst
        self._amount = amount
        self._date = date

    def apply(self):
        # TODO
        pass

    @property
    def amount(self):
        return self._amount

    @property
    def date(self):
        return self._date

    @property
    def source(self):
        return self._src

    @property
    def destination(self):
        return self._dst
