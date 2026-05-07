import operator

operator = input("Enter a operator {+, -, *, /}: ")
num1 = float(input("Enter a Number: "))
num2 = float(input("Enter a Number: "))
result = 0

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1*num2
elif operator == "/":
    result = num1/num2

print(result)
