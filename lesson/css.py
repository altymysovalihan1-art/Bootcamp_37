
#
# n = 5                                               #     *         *
#                                                     #     **       **
# for i in range(n):                                  #     ***     ***
#     print("*" * (i + 1), end="")                    #     ****   ****
#     print(" " * (2 * (n - i - 1)) + "*" * (i + 1))  #     ***********
#                                                     #     ****   ****
# for i in range(n - 2, -1, -1):                      #     ***     ***
#     print("*" * (i + 1), end="")                    #     **       **
#     print(" " * (2 * (n - i - 1)) + "*" * (i + 1))  #     *         *
#
# def decorator(func):
#     def wrapper():
#         print("before functain call")
#         func()
#         print("After function call")
#     return wrapper()
# @decorator
# def say_hello():
#     print("hello!")
# say_hello()
#
# def buble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
#     return arr
#
# numbers = [64, 34, 25, 12, 22]
# print(buble_sort(numbers))
#
# n = 5
# for i in range(n):
#     print(' '*(n-i-1) + '*'*(2*i+1))
# for i in range(n-2, -1, -1):                # >>>
#     print(' '*(n-i-1) + '*'*(2*i+1))
#
# def factorial(n):
#     return 1 if n <= 1 else n * factorial(n-1)
#
# print(factorial(5))
#
# def fibonacci(n):
#     a, b = 0, 1
#     for _ in range(n):
#         yield a
#         a, b = b, a + b
#
# print(list(fibonacci(10)))
#
# import time
#
# for size in range(1, 6):
#     n = size
#     for i in range(n):
#         print(' '*(n-i-1) + '*'*(2*i+1))
#     for i in range(n-2, -1, -1):
#         print(''*(n-i-1) + '*'*(2*i+1))
#     print("___")
#     time.sleep(1)

#
# n = 8
# for i in range(n):
#     for j in range(n):
#         if (i + j) % 2 == 0:
#             print('█', end='')
#         else:
#             print(' ', end='')
#     print()

# import math
#
# n = 20
# for i in range(n):
#    x = i * 0.5
#    wave = int(10 * math.sin(x) + 10)
#    print(' ' * wave + '*')

#
# import time
# import os
#
# while True:
#     current_time = time.strftime("%H:%M:%S")
#     os.system('cls' if os.name == 'nt' else 'clear')
#     print("╔══════════╗")
#     print("║ " + current_time + " ║")
#     print("╚══════════╝")
#     time.sleep(1)


# import random
#
# width, height = 20, 10
# maze = [['█' for _ in range(width)] for _ in range(height)]
#
# # Начальная точка
# x, y = 1, 1
# maze[y][x] = ' '
#
# # Создаем проходы
# for _ in range(100):
#     dx, dy = random.choice([(0,1),(0,-1),(1,0),(-1,0)])
#     nx, ny = x + dx*2, y + dy*2
#     if 0 < nx < width-1 and 0 < ny < height-1 and maze[ny][nx] == '█':
#         maze[y+dy][x+dx] = ' '
#         maze[ny][nx] = ' '
#         x, y = nx, ny
#
# # Вывод лабиринта
# for row in maze:
#     print(''.join(row))

# Для терминалов с поддержкой цветов
# colors = ['\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m', '\033[96m']
# reset = '\033[0m'
#
# n = 6
# for i in range(n):
#     color = colors[i % len(colors)]
#     print(color + '🟥' * (i+1) + ' ' * (2*(n-i-1)) + '🟦' * (i+1) + reset)
# for i in range(n-2, -1, -1):
#     color = colors[i % len(colors)]
#     print(color + '🟥' * (i+1) + ' ' * (2*(n-i-1)) + '🟦' * (i+1) + reset)


#
# import random
# import time
# import os
#
# chars = "01"
# width = 50
#
# while True:
#     os.system('cls' if os.name == 'nt' else 'clear')
#     for _ in range(20):
#         line = ''.join(random.choice(chars) for _ in range(width))
#         print(line)
#     time.sleep(0.1)


# import math
# import time
# import os
#
# while True:
#     os.system('cls' if os.name == 'nt' else 'clear')
#     for y in range(-10, 11):
#         line = ''
#         for x in range(-30, 31):
#             dist = math.sqrt(x*x + y*y)
#             angle = math.atan2(y, x)
#             value = math.sin(dist * 0.5 - time.time() * 3 + angle)
#             if value > 0.5:
#                 line += '*'
#             else:
#                 line += ' '
#         print(line)
#     time.sleep(0.1)
#
# import math
# import time
# import os
#
# while True:
#     os.system('cls' if os.name == 'nt' else 'clear')
#     for y in range(-10, 11):
#         line = ''
#         for x in range(-30, 31):
#             dist = math.sqrt(x*x + y*y)
#             angle = math.atan2(y, x)
#             value = math.sin(dist * 0.5 - time.time() * 3 + angle)
#             if value > 0.5:
#                 line += '*'
#             else:
#                 line += ' '
#         print(line)
#     time.sleep(0.1)


# import math
#
#
# def draw_solar_system():
#     planets = [
#         {'name': 'Sun', 'distance': 0, 'size': 3, 'speed': 0},
#         {'name': 'Mercury', 'distance': 5, 'size': 1, 'speed': 4.1},
#         {'name': 'Venus', 'distance': 8, 'size': 2, 'speed': 1.6},
#         {'name': 'Earth', 'distance': 11, 'size': 2, 'speed': 1},
#         {'name': 'Mars', 'distance': 14, 'size': 1, 'speed': 0.5},
#     ]
#
#     for time in range(100):
#         print(f"\nTime: {time}")
#         for planet in planets:
#             if planet['distance'] > 0:  # Не солнце
#                 angle = time * planet['speed'] * 0.1
#                 x = planet['distance'] * math.cos(angle)
#                 y = planet['distance'] * math.sin(angle)
#                 print(f"{planet['name']}: ({x:.1f}, {y:.1f})")


# draw_solar_system()


import math
math.sqrt(16)

from math import pi
print(pi)

try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot ката by zero")
finally:
    print("Done")

