#
# # Заполните анкету"
# student = {
#     'last_name': 'Алтымышов ',
#     'first_name': 'Алихан'
# ЗАДАЧА 1
# groups = [int(input()) for _ in range(5)]
#
# for i, s in enumerate(groups, 1):
#     if s > 18:
#         print(f"Группа {i}: исключено {s-18}")
#     elif s < 18:
#         print(f"Группа {i}: нужно {18-s}")

# чадача 2
# found_solution = False
#
# for bulls in range(0, 11):
#     for cows in range(0, 21):
#         calves = 100 - bulls - cows
#
#         if calves >= 0:
#             total_cost = bulls * 10000 + cows * 5000 + calves * 1000
#             if total_cost == 100000:
#                 print(bulls, cows, calves)
#                 found_solution = True
#                 break
#     if found_solution:
#         break
#
# # Если решение не найдено
# if not found_solution:
#     print("-1 -1 -1")
# Задача 3

# X = float(input())
# Y = float(input())
#
# day = 1
# distance = X
#
# while distance < Y:
#     distance *= 1.1
#     day += 1
#
# print(day)

# ЗАДАЧА 4
#
# while True:
#     password = input("Введите парол: ")
#     if len(password) < 8:
#         print("Пароль слишком кароткий!")
#         continue
#     if "123" in password or 'abc' in password:
#         print("Нельзя повторят!")
#         continue
#     print('Пароль принать!')
#     break

#
# X = float(input("Введите X (первый день, км): "))
# Y = float(input("Введите Y (цель, км): "))
#
# day = 1
# while X < Y:
#     X *= 1.1
#     day += 1
#
# print(day)
#


# Задача 5
# a = float(input("введите цифру: "))
# b = float(input("введите цифру: "))
# op = input("введите символ + - * / //: ")
#
# if op == '+':
#     print(a + b)
# elif op == '-':
#     print(a - b)
# elif op == '*':
#     print(a * b)
# elif op == '/':
#     print("Ошибка: деление на 0") if b == 0 else print(a / b)
# elif op == '//':
#     print("Ошибка: деление на 0") if b == 0 else print(a // b)
# else:
#     print("Неверный символ")
#
# ЗАДАЧА 6.  Типы данных
# 1 'integer(int)' -> 'калдыксыз сандарэ
# 2 float -> калдыктуу сандар
# 3 string(str) -> создор
# 4 Boolean(bool) -> булевая значения
# 5 list -> []
# 6 tuple() -> кортеж {}
# 7 dictionary(dict) -> {}
#  7 set() -> множество {}

# attempt = []
# count = 0
#ЗАДАЧА 7
# while True:
#     num = input("Введите цифру: ")
#     attempt.append(num)
#     count += 1
#     if num == "1":
#         print("Программа завершена.")
#         break
#
# print("Количество попыток:", count)
# print("Список попыток:", attempt)


# ЗАДАЧА 8
# my_set = {1, 2, 3, 3, 2}
# print("Множество:", my_set)
#
#
# my_dict = {"имя": "Алихан", "возраст": 16, "город": "Бишкек"}
# print("Словарь:", my_dict)
#
#
# my_tuple = (10, 20, 30)
# print("Кортеж:", my_tuple)
#
# my_list = [5, 10, 15, 20]
# print("Список:", my_list)

# ЗАДАЧА 9
# mkdir() -> новая папка
# ls -> рабочий стол
# touch -> вайл ачат
# pwd -> местонохаждения
# cd -> 'выход до Home'
# cleaz -> 'очистить терминал'
# zmzf -> 'удаляеть папку'

# ЗАДАЧА 10
# while -> цикл шарт чыныгы болгондо гана блогун аткарат,итерируемого обьектиге байланышпайт.
# for цикли -> элементердин обьектисине(тизме, диапазонсап, ж.б.) отуу учун колдонулат.





