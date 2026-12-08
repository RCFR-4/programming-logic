# Create a menu for addition, subtraction, multiplication and division using while, match-case, break and continue, handling invalid options and division by zero.

while True:
    print("1 - Addition")
    print("2 - Subtraction")
    print("3 - Multiplication")
    print("4 - Division")
    print("0 - Exit")

    op = int(input("Choose an option: "))

    if op > 0 and op <= 4:
        n1 = float(input("Enter the first number: "))
        n2 = float(input("Enter the second number: "))

    match op:
        case 1:
            print(f"\nResult: {n1 + n2:.2f}")
        case 2:
            print(f"\nResult: {n1 - n2:.2f}")
        case 3:
            print(f"\nResult: {n1 * n2:.2f}")
        case 4:
            if n2 == 0:
                print("\nCannot divide by zero.\n")
                continue
            else:
                print(f"\nResult: {n1 / n2:.2f}")
        case 0:
            print("\nProgram terminated.\n")
            break
        case _:
            print("\nInvalid option. Try again.\n")
            continue

    print("\n---------------\n")