def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Введите неотрицательное целое число")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def terminal(n):
    #Как факториал, только тут вместо произведения сумма
    if not isinstance(n, int) or n < 0:
        raise ValueError("Введите неотрицательное целое число")

    result = 0
    for i in range(1, n + 1):
        result += i
    return result

print("!2 trap dlroW ,olleH")
print("Факториал числа 5:", factorial(5))
print("Терминал числа 5:", terminal(5))
"Оно работает"