import json
#
# student = {
#     'name': 'argen',
#     'age': '16',
#     'comment': 'argen girlga tiushet' # словы
# }
# with open('student.json', 'w', encoding='utf-8') as f:
#     json.dump(student, f,censure_ascill=False,indent=4)
#
# with open('student.json', 'r') as f:
#     reader =json.load(f)
#     print(reader)

# info = {'argen': 16}
# dict_str = json.dumps(info)
# print(type(dict_str))
# print(dict_str)
# print(type(info))
# info1 = '{"argen": 16}'
# str_dict = json.loads(info1)
# print(str_dict)

#
# key = {
#     'password': 'bootcamp37'
# }
# with open('al.json', 'w') as password:
#     json.dump(key, password, indent=5)
#
# while True:
#     a = input('Введите  пароль:')
#     if a == key['password']:
#         print('пароль верный')
#         break
#     else:
#         print('неверный пароль.')


import json

book = "library.json"

def load_books():
    try:
        with open(book, 'r') as f:
            return json.load(f)
    except:
        return []

def save_books(books):
    with open(book, 'w') as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def add_book(books):
    books.append({
        "title": input("Название: "),
        "author": input("Автор: "),
        "year": int(input("Год: "))
    })
    save_books(books)
    print("Книга добавлена!")

def remove_book(books):
    title = input("Название для удаления: ")
    books[:] = [b for b in books if b['title'].lower() != title.lower()]
    save_books(books)
    print("Книга удалена!")

def search_books(books):
    term = input("Поиск: ").lower()
    found = [b for b in books if term in b['title'].lower() or term in b['author'].lower()]
    for book in found:
        print(f"{book['title']} - {book['author']} ({book['year']})")

def list_books(books):
    for book in books:
        print(f"{book['title']} - {book['author']} ({book['year']})")

def main():
    books = load_books()
    while True:
        print("\n1. Добавить 2. Удалить 3. Найти 4. Все 5. Выход")
        choice = input("Выбор: ")
        if choice == '1': add_book(books)
        elif choice == '2': remove_book(books)
        elif choice == '3': search_books(books)
        elif choice == '4': list_books(books)
        elif choice == '5': break

main()


