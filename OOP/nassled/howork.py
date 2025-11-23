class Adam:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.balance = 0
        self.comp = False

    def info(self):
        return f'{self.name}, {self.age}'

    def get_balance(self):
        return f'Ваш баланс: {self.balance} som'

    def set_balance(self, balance):
        self.balance = balance

    def get_comp(self):
        return self.comp

    def change_comp(self):
        self.comp = True

    def buy(self, price):
        if price > 100000:
            percent = 0.005
        else:
            percent = 0.01

        fee = price * percent
        total = price + fee

        if self.balance < total:
            return f'Недостаточно средств! Нужно {total} som'

        self.balance -= total
        return (f'Покупка успешна!\n'
                f'Сумма: {price} som\n'
                f'Комиссия: {fee} som\n'
                f'Итого списано: {total} som\n'
                f'Новый баланс: {self.balance} som')


class Ata(Adam):
    def __init__(self, name, age, city):
        self.city = city
        super().__init__(name, age)

    def info(self):
        return f'{self.name}, {self.age}, {self.city}'


class Dair(Ata):
    def __init__(self):
        super().__init__('Diana', 35, 'Bishkek')


adam = Adam('Adam', 35)
adam.set_balance(153000)

print(adam.buy(100000))   # комиссия 1%
print(adam.buy(50000))    # комиссия 0.5%
print(adam.get_balance())