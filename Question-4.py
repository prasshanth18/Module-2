def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact


rows = int(input("Enter the number of rows: "))

for n in range(rows):
    for space in range(rows - n - 1):
        print(" ", end="")
    for k in range(n + 1):
        value = factorial(n) // (factorial(k) * factorial(n - k))
        print(value, end=" ")
    print()
