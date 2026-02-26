def welcome_message(msg, name):
    return f"{msg}, {name}!"

name = input('Digite seu nome: ')
print(welcome_message('É um prazer te conhecer', name))
