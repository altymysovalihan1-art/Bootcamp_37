#
# i = 0
# while i in range(1, 20, 2):
#     print(i)

# ali = input("Ввидите число: ")
# print("Колличество цифр: ",len(ali))

#
# while True:
#     a = input('Your name: ')
#     if a == 'q':
#         print('conyn')
#         break

import string


while True:
    name = input('Введите пароль: ')

    if len(name) < 8:
        print('Короткий!')
        continue

    if "123" in name or 'abs' in name.lower():
        print('Нельзя повторять!')
        continue

    has_digit = False
    has_letter = False
    has_symbol = False

    for a in name:
        if a.isdigit():
            has_digit = True
        elif a.isalpha():
            has_letter = True
        else:
            has_symbol = True

    if not has_digit:
        print('Без цифр ошибка')
        continue

    if not has_letter:
        print('Без букв ошибка')
        continue

    if not has_symbol:
        print('Без "символов" ошибка')
        continue

    print('Пароль принят!')
    break







