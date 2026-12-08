# Read a student's name and three grades, validate grades between 0 and 10, calculate the average and use nested conditionals to classify the student as passed with an average of at least 7, in recovery with an average between 5 and below 7, or failed with an average below 5.

name = input("Enter the student's name: ")
n1 = float(input("Enter the first grade: "))
n2 = float(input("Enter the second grade: "))
n3 = float(input("Enter the third grade: "))

print(f"\nStudent: {name}")

if not (0 <= n1 <= 10 and 0 <= n2 <= 10 and 0 <= n3 <= 10):
    print("Invalid grades")
else:
    average = (n1 + n2 + n3) / 3
    print(f"Average: {average:.2f}")

    if average >= 7:
        print("Status: Passed")
    elif average >= 5:
        print("Status: Recovery")
    else:
        print("Status: Failed\n")