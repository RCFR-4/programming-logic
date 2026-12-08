# Read a positive quantity of integers and store them in a list. Display the original list, sum, arithmetic average, largest and smallest numbers, and the list in ascending order.

quantity = int(input("Enter the quantity of integers: "))

if quantity > 0:
    numbers = []

    for i in range(quantity):
        n = int(input(f"Enter number {i + 1}: "))
        numbers.append(n)

    print(f"\nOriginal list: {numbers}")

    print(f"\nSum: {sum(numbers)}")
    print(f"Average: {sum(numbers) / len(numbers):.2f}")
    print(f"Maximum: {max(numbers)}")
    print(f"Minimum: {min(numbers)}")

    numbers.sort()
    print(f"Sorted list: {numbers}")
else:
    print("Invalid quantity")