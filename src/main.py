
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print("Hello, World!")
print("Факториал числа 5:", factorial(5))
