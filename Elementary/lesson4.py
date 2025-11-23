# #
# boolean (bool) -> булевая значения
#          /  \
#        True  False


# while True:
#     password = input('Введите пароль')
#     if len(password) > 8:
#         print('пароль тура')
#         continue
#

while True:
    password = input("Введите парол: ")
    if len(password) < 8:
        print("Пароль слишком кароткий!")
        continue
    if "123" in password or 'abc' in password:
        print("Нельзя повторят!")
        continue
    print('Пароль принать!')
    break



















