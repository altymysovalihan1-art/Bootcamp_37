

#
# add = lambda a, b: a + b
# print(add(1, 2))
#
# def my_info(name, age):
#     if name == 'jiba':
#         return f'{name}, {age}'
#     else:
#         return 'eror'
#
# print(my_info('jip',18))
#
# def func(x):
#     counter = x
#     while counter <= 6:
#         res = counter * 2
#         return 'count: {counter} res: {res}'
# print(func(2))
#
#
# counter = 2
# func = lambda x: x * 2
# while counter <= 6:
#     res = func(counter)
#     print('f count: {counter} res:')
#     break


name = lambda x: x * 2
print(name(5))

alok = lambda x: x % 2 == 0
print(alok(4))
print(alok(5))

palmer = lambda x, y: x + y
print(palmer(3, 7))

beckham = ["apple", "banana", "cherry", "date"]
max_beckham = max(beckham, key=lambda s: s[-1])
print(max_beckham)


num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
one_num = [x for x in num if (lambda x: x % 2 == 0)(x)]
print(num)


















