def check_predecessor(number):
    return number - 1


def check_successor(number):
    return number + 1

number = int(input('Digite um número: '))

predecessor = check_predecessor(number)
successor = check_successor(number)

print(
    f"Analisando o valor {number} "
    f"seu antecessor é {predecessor} "
    f"e o sucessor é {successor}"
)