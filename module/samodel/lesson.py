
         #1
mg = ["яблоко", "банан", "апельсин", "киви"]

try:
    index = int(input("индекс фрукта: "))
    print((mg)[index])
except ValueError:
    print("нормальный сан жаз тамга жазбай: ")
except IndexError:
    print("мындай индекс жок!")

       #2
clowar = {
    "apple": "яблоко",
    "banana": "банан",
    "orange": "апельсин"
}

try:
    word = input("скажите словва на англиском: ").lower()
    print(clowar[word])
except KeyError:
    print("мындай соз жок словарьда!")

def summa(*args):
    s = 0
    for num in args:
        s += num
    return s

print(summa(1, 2, 3))
print(summa(10, 20))
print(summa(5))















