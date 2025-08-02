# Ask user for input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Ask user for operation
operation = input("Enter operation (+, -, *, /): ")

# Perform operation
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero!"
else:
    result = "Error: Invalid operation!"

# Display user result
print(f"{num1} {operation} {num2} = {result}")
