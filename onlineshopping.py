class InsufficientFundsError(Exception):
    pass


class InvalidRefundError(Exception):
    pass


class ShoppingAccount:
    def __init__(self, customer_name, balance):
        self.customer_name = customer_name
        self.balance = balance
        self.amount = 0

    def purchase(self, amount):

        if not isinstance(amount, (int, float)):
            raise TypeError('amount is not nemeric')
        elif amount <= 0:
            raise ValueError('amount is zero or negative')
        elif amount > self.balance:
            raise InsufficientFundsError('insufficient balance')
        else:
            self.amount = amount + self.amount
            self.balance -= amount
            print('Customer Name:', self.customer_name)
            print('Purchase Amount:', amount)
            return f'Remaining Balance: {self.balance}'

    def refund(self, r_amount):
        if not isinstance(r_amount, (int, float)):
            raise TypeError('refund amount is not numeric')
        elif r_amount <= 0:
            raise ValueError('refund amount is less than or equals zero')
        elif r_amount > self.amount:
            raise InvalidRefundError('refund exceeds the purchase amount')
        else:

            self.balance += r_amount
            self.amount = self.amount - r_amount
            print('refund amount:', r_amount)
            return f'Remaining Balance: {self.balance}'


obj = ShoppingAccount('shawn', 10000)
try:
    print(obj.purchase(3000))
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)
except InsufficientFundsError as e:
    print(e)
else:
    print('Purchase successful')
# finally:
#     print('transaction successful')
try:
    print(obj.refund(1000))
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)
except InvalidRefundError as e:
    print(e)
else:
    print('refund successful ')
finally:
    print('transaction successful')

