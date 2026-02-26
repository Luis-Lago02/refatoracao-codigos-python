import math

def double(number):
    return number * 2

def triple(number):
    return number * 3

def square_root(number):
    return math.sqrt(number)

number = int(input('Digite um número: '))

double_result = double(number)
triple_result = triple(number)
square_root_result = square_root(number)

print(f"O dobro de {number} é {double_result}")
print(f"O triplo de {number} é {triple_result}")
print(f"A raiz quadrada de {number} é {square_root_result:.2f}")