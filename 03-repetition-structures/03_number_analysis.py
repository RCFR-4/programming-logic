# Read a positive quantity of integers using for and range(), calculate their sum and average, and count even, odd, positive, negative and zero values using accumulators and counters without collections.

quantity = int(input("Enter the quantity of integers: "))

if quantity <= 0:
    print("Invalid quantity")
else:
    total = 0
    even_count = 0
    odd_count = 0
    positive_count = 0
    negative_count = 0
    zero_count = 0

    print()

    for i in range(quantity):
        n = int(input(f"Enter number {i + 1}: "))

        total += n

        if n % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

        if n > 0:
            positive_count += 1
        elif n < 0:
            negative_count += 1
        else:
            zero_count += 1

    average = total / quantity

    print(f"\nSum: {total}")
    print(f"Average: {average:.2f}")
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")
    print(f"Positive numbers: {positive_count}")
    print(f"Negative numbers: {negative_count}")
    print(f"Zeros: {zero_count}\n")