# Read a positive quantity of integers and use separate functions to receive and return a list of numbers, calculate their sum and arithmetic average, and return the largest and smallest numbers together. Reuse the sum function to calculate the average and display all results in the main program.

def read_numbers(quantity):
    numbers = []

    for i in range(quantity):
        number = int(input("Enter a number: "))
        numbers.append(number)

    return numbers


def calculate_sum(numbers):
    return sum(numbers)


def calculate_average(numbers):
    return calculate_sum(numbers) / len(numbers)


def find_extremes(numbers):
    return max(numbers), min(numbers)


quantity = int(input("Enter the quantity of numbers: "))

if quantity > 0:
    numbers = read_numbers(quantity)

    print(f"\nNumbers: {numbers}\n")

    print(f"Sum: {calculate_sum(numbers)}")
    print(f"Average: {calculate_average(numbers):.2f}")

    largest, smallest = find_extremes(numbers)

    print(f"Largest number: {largest}")
    print(f"Smallest number: {smallest}")
else:
    print("Invalid quantity")