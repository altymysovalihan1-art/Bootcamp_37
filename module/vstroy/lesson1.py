import random
from random import randint, choice, choices,sample, random

# print(random.random())
# print(random.randint(1, 10))
# print(random.choice([1, 2, 3, 4]))

#
# n = ['apple', 'banana', 'chery']
# print(random.choice(n))

# nam = ['izat', 'kairat', 'daniel', 'argen','alizbar']
# print(f'мен сигарет чегем {random.choice(nam)}')
# name = ['♠','♥','♣','♦']
# print(f'карты {random.choice(name)}')
#
# import random
# orel_reshka = ['Орeл', 'Решка']
# print(random.choice(orel_reshka))

# print(randint(1, 10))
# a = randint(1, 10)
# num = 6
# d = 0
#
# while True:
#     all = int(input("Пиши число: "))
#     d += 1
#
#     if all == num:
#         print("поздравлаю! ты угадал "
# "число: ")
#         print("kоличество папыток:", d)
#         break
#     else:
#         print("Холодно")

import random
print(random.randint(1, 6))


import random
word = "python"
print(random.choice(word))

import random
students = ["alizbar", "argen", "aibek", "aidin", "nurel"]
print(random.choice(students))

import random
num = random.sample(range(1, 50), 6)
print(num)

import random
num1 = [1, 2, 3, 4, 5]
random.shuffle(num1)
print(num1)

import random
import string

chars = string.ascii_letters + string.digits + "@#$%&"
password = ''.join(random.choice(chars) for _ in range(8))
print(password)

import random
text = ("Python, java, c++, javascript")
word = text.split()
print(random.choice(word))
