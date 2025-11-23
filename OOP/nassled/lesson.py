import time

from cloudinit.stages import read_runtime_config
from paramiko.packet import first_arg


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def info(self):
#         return f'{self.name}, {self.age}'
#
# class Docherniy(Person):
#     def __init__(self):
#         super().__init__('dair', 18)
# #
# class Dair(Docherniy):
#     def __init__(self):
#         super().__init__('Alina', 25)


# d = Docherniy()
# print(d.info())
# def info(self):
 #      return self.

#
# class Animal:
#      def breathe(self):
#          print("Я Дышу")
#
# class Dog(Animal):
#     def gav(self):
#         print("Гав")
#
# class Cat(Animal):
#     def meow(self):
#         print("Мяу")

# dog = Dog()
# cat = Cat()
# dog.breathe()
# dog.gav()
# cat.breathe()
# cat.meow()
# class Car:
#     def __init__(self, brand, year ):
#         self.brand = brand
#         self.year = year
#
# class Sportcar(Car):
#     def __init__(self, brand, year, max_speed):
#         super().__init__(brand, year)
#         self.max_speed = max_speed
#
#     def show_info(self):
#         print(f"Марка: {self.brand}, Год: {self.year}, Макс. скорость: {self.max_speed} км.ч")
#
# sport_car = Sportcar("Ferari", 2023, 350)
# sport_car.show_info()
#
# class Fruit:
#     def eat(self):
#         print("Фрукт съеден")
#
# class Apple(Fruit):
#     def eat(self):
#         print("Яблоко съедено")
#
# apple = Apple()
# apple.eat()
#
# class Computer:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def display_info(self):
#         print(f"комьютер: {self.brand} {self.model}")
#
# class CPU(Computer):
#     def __init__(self, brand, model, cores, processor):
#         super().__init__(brand, model)
#         self.cores = cores
#         self.processor = processor
#
#     def display_info(self):
#         super().display_info()
#         print(f"Процесор {self.processor}, ядер: {self.cores}")
#
# class GPU(Computer):
#     def __init__(self, brand, model, vram):
# #         super().__init__(brand, model)
#         self.vram = vram
#
#     def display_info(self):
#         super().display_info()
#         print(f"Видиокарта, VRAM: {self.vram} ГБ")
#

# cpu = CPU("Dell", "XPS", 8, "Inter i7-12700H")
# gpu = GPU("ASUS", "Rog", 12)
#
# cpu.display_info()
# gpu.display_info()

#
# class Switch:
#     def __init__(self):
#         self.state = False
#
#     def turn_on(self):
#         self.state = True
#         print("Сейчас: включен")
#
#     def turn_off(self):
#         self.state = False
#         print("Сейчас: выключен")
#
#     def toggle(self):
#         self.state = not self.state
#         print("Состояние переключено. Сейчас:", "включен" if self.state else "выключен")
#
#     def show(self):
# #         print("Сейчас:", "включен" if self.state else "выключен")
# #
# # s = Switch()
# # s.turn_on()
# s.turn_off()
# s.toggle()
# s.show()

#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def info(self):
#         return f'{self.name} is {self.age} year old.'
#




# p = Person('elena', 22)
# print(p.name)
# print(p.age)
#
# class Private:
#     def __init__(self, email, password):
#         self.email = email
#         self.password = password
#

#
# class Danilel:
#     def __init__(self, phone, instagram):
#         self._phone = phone
#         self.__instagram = instagram
#
#         def  phone(self):
#             return self._phone
#         def
#
# d = Danilel(123432123,'fewboy')
# print(d.phone())





# class Phone:
#     def __init__(self, model):
#         self.number =  model
#
#     def __call__(self, number):
#         print(f'{self.number}: Идет званок на номер {number}...')
#         self.__calling()
#         print('alo')
#
#     def __calling(self):
#         for i in range(5):
#             print('...')
#             time.sleep(1)
#
#
# p = Phone('REdmi')
# p.__call__(996777754615)
#


class Mbank:
    def __init__(self, last_name, first_name):
        self.name = first_name
        self.surname = last_name
        self.__balance = 0
        self.__limit = False

    def __verify(self):
        self.__limit = True

    def get_balance(self):
        return f'Ваш баланс {self.__balance}'

    def set_balense(self, money):
        self.__balance = money

    def info(self):
        return f'имя: {self.name} \nФамилия:{self.surname}'

    def market(self, x):
        if self.__balance >= x:
            if x <= 100000:
                self.__balance -= x
                print('Удача оплато прашла! ',x, 'som')
            else:
                if self.__limit:
                    self.__balance -= x
                    print('balns jetti')
                else:
                    print('недостачно средсв')
        else:
            print(f'недостачно средсв{self.__balance} som')


online = Mbank('Ramazanov', 'rusalka')
online.set_balense(150000)
# print(online.info())
online.market(99000)
print(online.get_balance())

# password = 'help32'
# h = input('Введите пароль:')
# if len(h) > 8:
#     if h == password:
#         print('hello')
# else:
#     if len(h) < 8:
#         if h != password:
#             print('Error')