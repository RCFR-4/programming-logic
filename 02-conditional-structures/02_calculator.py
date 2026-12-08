# Read two numbers and an operator, perform addition, subtraction, multiplication or division using match-case, and handle invalid operators and division by zero.

n1 = float(input("Enter the first number: "))
n2 = float(input("Enter the second number: "))
op = input("Enter the operator (+ - * /): ")

match op:
    case "+":
        print(f"Addition: {n1 + n2:.2f}")
    case "-":
        print(f"Subtraction: {n1 - n2:.2f}")
    case "*":
        print(f"Multiplication: {n1 * n2:.2f}")
    case "/":
        if n2 == 0:
            print("Invalid division")
        else:
            print(f"Division: {n1 / n2:.2f}")
    case _:
        print("Invalid operator")