def numbers_sum(num1, num2):
    return f"A soma entre {num1} e {num2} é {num1 + num2}"

numbers = []

for number in range(2):
    numbers.append(int(input(f"digite o {number+1}º número: ")))

print(numbers_sum(numbers[0], numbers[1]))