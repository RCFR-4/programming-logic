# Read the positive order of a square matrix and its integer elements. Store the elements in nested lists, display the matrix and identify the elements of its main and secondary diagonals. Display both diagonals and their respective sums.

order = int(input("Enter the order of the matrix: "))

if order <= 0:
    print("Invalid order")
else:
    matrix = []

    for i in range(order):
        row = []

        for j in range(order):
            number = int(input(f"Element [{i}][{j}]: "))

            row.append(number)

        matrix.append(row)

    main_diagonal = []
    secondary_diagonal = []
    main_sum = 0
    secondary_sum = 0

    print("\nMatrix:\n")

    for row in matrix:
        print(*row)

    for i in range(order):
        for j in range(order):
            if i == j:
                main_diagonal.append(matrix[i][j])
                main_sum += matrix[i][j]

            if i + j == order - 1:
                secondary_diagonal.append(matrix[i][j])
                secondary_sum += matrix[i][j]

    print(f"\nMain diagonal: {main_diagonal}")
    print(f"Sum of the main diagonal: {main_sum}")

    print(f"\nSecondary diagonal: {secondary_diagonal}")
    print(f"Sum of the secondary diagonal: {secondary_sum}\n")