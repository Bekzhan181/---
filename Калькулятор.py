
print("MY FIRST PYTHON CALCULATOR")

num1 = float(input("Enter first number: "))
operator = input("Choose (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/" and num2 != 0:
    print("Result:", num1 / num2)
else:
    print("Invalid operation")
