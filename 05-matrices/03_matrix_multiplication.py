# Read the dimensions of two matrices and validate that they are positive and compatible for multiplication. Read their integer elements, store them in nested lists and perform matrix multiplication using loops. Display both original matrices and the resulting matrix.

rows_a = int(input("Enter the number of rows in matrix A: "))
columns_a = int(input("Enter the number of columns in matrix A: "))

rows_b = int(input("\nEnter the number of rows in matrix B: "))
columns_b = int(input("Enter the number of columns in matrix B: "))

if rows_a <= 0 or columns_a <= 0 or rows_b <= 0 or columns_b <= 0:
    print("Invalid dimensions")
elif columns_a != rows_b:
    print("Incompatible matrices")
else:
    a = []
    b = []
    result = []

    print("\nElements of matrix A:")

    for i in range(rows_a):
        row = []

        for j in range(columns_a):
            number = int(input(f"Element [{i}][{j}]: "))

            row.append(number)

        a.append(row)

    print("\nElements of matrix B:")

    for i in range(rows_b):
        row = []

        for j in range(columns_b):
            number = int(input(f"Element [{i}][{j}]: "))

            row.append(number)

        b.append(row)

    for i in range(rows_a):
        row = []

        for j in range(columns_b):
            row.append(0)

        result.append(row)

    for i in range(rows_a):
        for j in range(columns_b):
            for k in range(columns_a):
                result[i][j] += a[i][k] * b[k][j]

    print("\nMatrix A:\n")

    for row in a:
        print(*row)

    print("\nMatrix B:\n")

    for row in b:
        print(*row)

    print("\nResulting matrix:\n")

    for row in result:
        print(*row)