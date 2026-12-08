# Read the positive dimensions of a matrix and its integer elements. Store the elements in nested lists, display the matrix and calculate the sum of all its elements.

rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of columns: "))

if rows <= 0 or columns <= 0:
    print("Invalid dimensions")
else:
    matrix = []

    for i in range(rows):
        row = []

        for j in range(columns):
            number = int(input(f"Element [{i}][{j}]: "))

            row.append(number)

        matrix.append(row)

    total = 0

    print("\nMatrix:\n")

    for row in matrix:
        print(*row)

        total += sum(row)

    print(f"\nSum of the elements: {total}\n")