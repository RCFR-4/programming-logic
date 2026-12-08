# Read two real numbers and an arithmetic operator. Implement separate functions for addition, subtraction, multiplication and division, each receiving two numbers and returning the result. Reject invalid operators and division by zero. Display the result of the selected operation.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+ - * /): ")

if operation == "+" or operation == "-" or operation == "*" or operation == "/":
    match operation:
        case "+":
            print(f"Addition: {add(number1, number2):.2f}")

        case "-":
            print(f"Subtraction: {subtract(number1, number2):.2f}")

        case "*":
            print(f"Multiplication: {multiply(number1, number2):.2f}")

        case "/":
            if number2 == 0:
                print("Invalid division")
            else:
                print(f"Division: {divide(number1, number2):.2f}")
else:
    print("\nInvalid operation\n")