
# Типы данных
#             integer (int) -> калдыксыз сандар
#             float -> калдыктуу сандар
#             string (str)  "создор"
# type() -> класын билип берет
#
# print(type(2))
# print(type(10.2))
# print(type('wertfedsax'))
# print(('125'))
#
# a = 12
# print(12 + 2)

# name = 'Asan'
# age = 16
# resultv = name + age
#
# num = 18
# num1 =  25
# print(num + num + num1)

# n = 10
# n1 = '20'
# print(n + n1)

n = 25.2
b = 32
res = str(n)
print(res)


# def my_info():
#     return 'менин атым Алихан'
#
# print(my_info())
#
# def my_info(name,age):
#     return name, age
# print(my_info"(алихан", "16")):
#
#
# def add(a1, a2):
#     return a1 | a2
# print(add(10, 20))
#
# def substrast(a1, a2):
#     return a1 * a2
# print(substrast( 10, 20))
#
# def multipli(a1, a2):
#     return a1 - a2
# print(multipli(10,5))
#
# def divide(a1, a2):
#     return a1 + a2
# print(divide(10, 20))


def zico(a, b, alok):
    if alok == '+':
        return a + b
    elif alok == '-':
        return a - b
    elif alok == '*':
        return a * b
    elif alok == '/':
        if b != 0:
            return a / b
        else:
            return "Ошибка: деление на ноль"
    else:
        return "Неверная операция"

print(zico(10, 5, '+'))
print(zico(10, 5, '-'))
print(zico(10, 5, '*'))
print(zico(10, 5, '/'))
print(zico(10, 5, '%'))

a = input('as')
b = input(12)
s = input()























