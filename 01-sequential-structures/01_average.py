# Read a student's name and three grades, calculate the arithmetic average and display the name and average.

name = input("Enter the student's name: ")
n1 = float(input("Enter the first grade: "))
n2 = float(input("Enter the second grade: "))
n3 = float(input("Enter the third grade: "))

average = (n1 + n2 + n3) / 3

print(f"\nStudent name: {name}")
print(f"Student average: {average:.2f}\n")