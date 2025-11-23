from jinja2.nodes import args_as_const


#
# def func(**kwargs):
#     for i, j in kwargs.items():
#         if j == 'jiba':
#             return kwargs.get('salary')
#
# print(func(name='jiba', salary=15000))
#
# def func(*args):
#     return sum(args)
#
# print(func(1, 5, 7))

def info_user(name, **kwargs):
    info = ", ".join(f"{k}: {v}" for k, v in kwargs.items())
    return f"Привет, {name}!" + (f" доп: {info}." if info else "")

def result(*args, **kwargs):
    print("Args:", args, "Kwargs:", kwargs)





















