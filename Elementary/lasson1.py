# # создаём пустой список
# my_list = []
#
# # добавляем данные
# my_list.append("Алихан")            # Ваше имя
# my_list.append(2009)             # Год рождения (пример)
# my_list.append("Python")         # Любимый язык программирования
#
# print(my_list)z

# x = 2
# print(x * x * x)

# mylist = []
# mylist.append(1)
# mylist.append(2)
# for item in mylist:
#     print(item)
# for item in range(6):
#     if item == 3: break
#     print(item)
# else:
#     print("Finally finished!")

# myListv = [9, 5, 4, 1, 3, 2,]
# heapq.heapifi(myList)
# print(myList)
# print(myList,[0])
# print("Привет мир!")



# import math
# print(math.sqrt(16))
# from math import ceil, floor
# print(ceil(3.7))
# print(floor(3.7))
# from math import *
#
# import math as m
#
# math.sqrt(16) == m.sqrt(16)
# import  math
# dir(math)
#
# def hello_word():
#     print('hello, World!')
#
# def add(x,y):
#     print("x is %s, y is %s" %(x, y))
#     return x + y
# add(5, 6)
#
# def varargs(*args):
#     return args
#
# varargs(1, 2, 3)
#
# def keyword_args(**kwargr):
#     return kwargr
#
# keyword_args(big="foot", loch="ness")
#
# def swap(x, y):
#     return x, y
#
# def add(x, y=10):
#     return x + y
#
# add(5)      # => 15
# add(5, 20)  # => 25
# (lambda x, y: x ** 2 + y ** 2)(2,1)
#
#
# x = 5
# y = 10
#
# if x > y:
#     print('x  больше y')
# else:
#     print('x не больше y')

# import random
# import string
#
# chars = string.ascii_letters + string.digits
# password = ""
#
# for i in range(16):
#     password += random.choice(chars)
#
#     print(password)

while True: print("результат: "+str(eval(input("Расчитать: "))))


#
# rows = 6                     # 1
# for i in range(rows):        # 2 2
#     for j in range(i):       # 3 3 3
#         print(i, end=' ')    # 4 4 4 4
#     print('\r')              # 5 5 5 5 5

# rows = 5
# b = 0
# for i in range(rows, 0, -1):     # 1 1 1 1 1
#     b += 1                       # 2 2 2 2
#     for j in range(1, i + 1):    # 3 3 3
#         print(b, end=' ')        # 2 2
#     print('\r')                  # 5

#
# rows = 5
# k = 2 * rows - 2
# for i in range(rows, -1, -1):         #             * * * * * *
#     for j in range(k, 0, -1):         #              * * * * *
#         print(end=' ')                #               * * * *
#     k = k + 1                         #                * * *
#     for j in range(0, i + 1):         #                 * *
#         print("*", end=" ")           #                  *
#     print("")

# import calendar        календарь
# yy = 2025  # year
# mm = 12    # month
# # display the calendar
# print(calendar.month(yy, mm))

# alhan = {
#     'password' 'alihan'
# }
#
# while True:
#     a = input('Введите  пароль:')
#     if a == alhan['password']:
#         print('пароль верный')
#         break
#     else:
#         print('неверный пароль.')
#
# #
# a = 100
# b = 100
# print(a + b)
