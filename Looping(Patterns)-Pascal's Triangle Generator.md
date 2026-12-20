# 🔺 Looping(Patterns)-Pascal's Triangle Generator in Python

This project demonstrates a simple Python program to generate **Pascal’s Triangle**, where the number of rows is provided by the user.

---

## 🎯 Aim

To write a Python program that generates **Pascal's Triangle** using numbers. The number of rows is accepted from the user.

---

## 🧠 Algorithm

1. Start the program.
2. Input the number of rows from the user.
3. Loop from 0 to the number of rows.
4. For each row:
   - Print appropriate spaces to shape the triangle.
   - Compute values using the formula:  
     \[
     C(n, k) = \frac{n!}{k!(n-k)!}
     \]
5. Print all rows of Pascal’s Triangle.
6. End the program.

---

## 🧪 Program

File: [`Question-4.py`](Question-4.py)

```python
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
```

## Sample Output

![Question 4 Program Output](assets/Question-4-Output.png)

## Result

The program was executed successfully and the expected output was obtained.
