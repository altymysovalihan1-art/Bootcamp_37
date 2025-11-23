from typing_extensions import reveal_type
from uaclient.util import retry

#
# def func(x, y):
#     try:
#         return x // y
#     except ZeroDivisionError:
#         return 'hello'
#     except TypeError:
#         return 'tht'
#     except ValueError:
#         print()
# try:
#   while True:
#         print('helo')
# except KeyboardInterrupt:
#     print("\nОшибка: Програмы")


def calculator():
    while True:
        try:
            a, b = float(input("Число 1: ")), float(input("Число 2: "))
            op = input("Операция (+, -, *, /): ")

            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                result = a / b
            else:
                raise ValueError("Неверная операция")

            print(f"Результат: {result}")
            break

        except ValueError:
            print("Ошибка ввода!")
        except ZeroDivisionError:
            print("0 го болунбойт!")

calculator()
















