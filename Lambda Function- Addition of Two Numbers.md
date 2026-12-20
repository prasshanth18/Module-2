# Lambda Function in Python: Addition of Two Numbers

## 🎯 Aim
To write a Python program that defines a **lambda function** which takes two arguments `a` and `b`, and returns their sum.

## 🧠 Algorithm
1. Get two integer inputs from the user.
2. Use a **lambda function** to define a function `f` that returns `a + b`.
3. Call the function with the user inputs and print the result.

## 🧾 Program

File: [`Question-3.py`](Question-3.py)

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

f = lambda a, b: a + b

print("Sum is:", f(num1, num2))
```

## Output

![Question 3 Program Output](assets/Question-3-Output.png)

## Result

The program was executed successfully and the expected output was obtained.
