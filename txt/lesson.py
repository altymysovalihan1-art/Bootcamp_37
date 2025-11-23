# f = open('hello.txt', 'w', encoding='utf-8')
# f.write('Alihan 16')
# f.close()
#
# e = open('hello.txt', 'r', encoding='utf-8')
# print(e.read())
# e.close()
#
# file = open('hello.txt', 'w+', encoding='utf-8')
# file.write('urmat dergaiet volosy helll')
# file.seek(3)
# print(file.read())
# file.close()

with open("file.txt", "r",
    encoding="utf-8") as f:
    content = f.read()
    print(content)

    with open("new_file.txt", "w", encoding="utf-8") as f:
        f.write("Привет, мир!\nЭто новая строка.\n")

    with open("new_file.txt", "r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())3

    with open("new_file.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
        print("Количество строк:", len(lines))

    with open("new_file.txt", "r", encoding="utf-8") as f:
        text = f.read()
        words = text.split()
        print("Количество слов:", len(words))

    print("Количество символов:", len(text))
    #
    new_text = text.replace("Привет", "Здравствуйте")
    with open("new_file.txt", "w", encoding="utf-8") as f:
        f.write(new_text)

    with open("new_file.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    del lines[0]
    with open("new_file.txt", "w", encoding="utf-8") as f:
        f.writelines(lines)
    #
    # files = ["file1.txt", "file2.txt", "file3.txt"]
    # with open("merged.txt", "w", encoding="utf-8") as outfile:
    #     for name in files:
    #         with open(name, "r", encoding="utf-8") as infile:
    #             outfile.write(infile.read() + "\n")
    #             print(files)

    with open("new_file.txt", "r", encoding="utf-8") as f:
        sorted_lines = sorted(f.readlines())
    with open("sorted.txt", "w", encoding="utf-8") as f:
        f.writelines(sorted_lines)
