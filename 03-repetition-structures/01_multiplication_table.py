# Read an integer and display its multiplication table from 1 to 10 using a for loop and range().

n = int(input("Enter an integer: "))

print(f"\nMultiplication table of {n}:")

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

print()