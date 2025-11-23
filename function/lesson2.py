
#
# def info(t: str, s=5000):
#  return t + s
#
# print(info('t', 5000))

#
# def info(name: str, salary=5000):
#     """
#
#     :param name:
#     :param salary:
#     :return:
#     """

def calculator(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    else:
        return "Неизвестная операция"

def omur_bayan_bio():
    return """
Омур Баян — талантливый и энергичный человек.
Он интересуется технологиями, программированием и образованием.
Стремится развиваться, изучать новое и помогать другим.
"""

def count_vowels(text):
    vowels = "аеёиоуыэюяAEЁIOUYaeiou"
    return sum(1 for ch in text if ch in vowels)

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


import random
def random_compliment(name):
    compliments = [
        "Ты сегодня просто супер!",
        "У тебя отличное настроение!",
        "Ты умеешь делать невозможное!",
        "Ты вдохновляешь других!",
        "С тобой всегда интересно!"
    ]
    return f"{name}, {random.choice(compliments)}"


print(calculator(5, 3, '+'))         # 8
print(calculator(7, 2, '*'))         # 14
print(omur_bayan_bio())
print(count_vowels("Привет, мир!"))  # Количество гласных
print(is_leap_year(2024))            # True
print(random_compliment("Омур"))     # Случайный комплимент




































