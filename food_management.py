class FoodNotAvailableError(Exception):
    pass


class InsufficientQuantityError(Exception):
    pass


class FoodOrder:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.menu = {
            'Pizza': {'price': 250, 'quantity': 100},
            'Burger': {'price': 120, 'quantity': 150},
            'Sandwich': {'price': 100, 'quantity': 8},
            'Pasta': {'price': 180, 'quantity': 5}
        }
        self.orders = {}
        self.discount_percent = 0
        self.discount = 0
        self.final_bill = 0

    def add_order(self, food_name, qty):
        if food_name not in self.menu:
            raise FoodNotAvailableError('Food are not available')
        elif type(qty) is not int:
            raise TypeError('Quantity must be numeric')
        elif qty <= 0:
            raise ValueError('quantity must be greater then 0')
        old_qty = self.orders.get(food_name, 0)
        total_qty = old_qty + qty
        if total_qty > self.menu[food_name]['quantity']:
            raise InsufficientQuantityError('ordered quantity exceeds available quantity')
        else:
            self.orders[food_name] = total_qty
            self.apply_discount(self.discount_percent)
            return total_qty

    def cancel_order(self, food_name, qty):
        self.food_name = food_name
        if food_name not in self.orders:
            raise FoodNotAvailableError(f'you havent ordered yet: {food_name}')
        elif type(qty) is not int:
            raise TypeError('Quantity must be numeric')
        elif qty <= 0:
            raise ValueError('Cancelled quantity must be positive integer')
        elif qty > self.orders[food_name]:
            raise ValueError('cancelled quantity exceeds ordered quantity')
        elif qty == self.orders[food_name]:
            self.orders.pop(food_name)
            self.apply_discount(self.discount_percent)
            return 0
        else:
            remaining_qty = self.orders[food_name] - qty
            self.orders[food_name] = remaining_qty
            self.apply_discount(self.discount_percent)
            return remaining_qty

    def calculate_bill(self):
        total_bill = 0
        for food_name, qty in self.orders.items():
            total_bill += qty * self.menu[food_name]['price']
        return total_bill

    def apply_discount(self, discount_percent):
        total_bill = self.calculate_bill()
        if type(discount_percent) is bool or not isinstance(discount_percent, (int, float)):
            raise TypeError('Discount is Not numeric')
        elif discount_percent < 0 or discount_percent > 100:
            raise ValueError('Discount must be between 0 and 100')
        else:
            self.discount_percent = discount_percent
            self.discount = (total_bill * discount_percent) / 100
            self.final_bill = total_bill - self.discount
            return self.final_bill

    def display_orders(self):
        print(f'Customer Name: {self.customer_name}')
        if len(self.orders) == 0:
            print('No orders placed')
        else:
            for food_name, qty in self.orders.items():
                print(
                    f"food: {food_name}   quantity: {qty}   price: {self.menu[food_name]['price']}   amount: {qty * self.menu[food_name]['price']}")
            print('sub total :', self.calculate_bill())
            # discount_amt=self.discount
            print('discount amount:', self.discount)
            print('total:', self.final_bill)


obj = FoodOrder('Rohit')
try:
    obj.add_order('Pizza', 20)
    obj.add_order('Burger',19)
except FoodNotAvailableError as e:
    print(e)
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)
except InsufficientQuantityError as e:
    print(e)
else:
    print('purchased order placed successfully')
try:
    obj.cancel_order('Pizza', 10)
    obj.cancel_order('Burger', 8)
except FoodNotAvailableError as e:
    print(e)
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)
else:
    print('order cancelled successfully')
try:
    obj.apply_discount(25)
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)
try:
    obj.display_orders()
finally:
    print('Transaction processing finished')