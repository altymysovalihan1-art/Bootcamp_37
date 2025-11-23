
#

# def snake_case():
#     pass

# class CamelCase:
#     def info(self):
#         return 'Hello CamelCase'
#
#
#
# cc = CamelCase()
# print(cc.info())
#
# class Adam:
#     def __init__(self, name, age): # atribut
#         self.x = name
#         self.y = age
#
# def info(self):
#     return self.x, self.y
#
# adam = Adam('Dair', 18)
# print(adam.info())
# print(Adam)

class ad:
    def __init__(self, name, age):
        self.a = name
        self.b = age

    def only_name(self):
        return self.a

    def only_age(self):
        return self.b
    #
    def reverse(self):
        return self.a[::-1]

    def change_name(self, new_name):
        self.a = new_name

    def change_age(self, new_age):
        self.b = new_age


onlu = ad('Alihan', 16)
onlu.change_name('alina')
onlu.change_age(18)
# print(onlu.only_name())
# print(onlu.only_age())

# print(onlu.reverse())

