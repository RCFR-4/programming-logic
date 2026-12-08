# Read nonnegative quantities of students enrolled in Mathematics and Physics and store their names in sets. Display all students, those enrolled in both subjects, those enrolled exclusively in each subject and those enrolled in only one subject, in alphabetical order. Display the total number of distinct students.

math_quantity = int(input("Number of Mathematics students: "))
physics_quantity = int(input("Number of Physics students: "))

if math_quantity < 0 or physics_quantity < 0:
    print("Invalid quantity")
else:
    math_students = set()

    print("\nMathematics students:")

    for i in range(math_quantity):
        m = input(f"Student {i + 1}: ")
        math_students.add(m)

    physics_students = set()

    print("\nPhysics students:")

    for i in range(physics_quantity):
        p = input(f"Student {i + 1}: ")
        physics_students.add(p)

    all_students = math_students | physics_students
    both_subjects = math_students & physics_students
    only_math = math_students - physics_students
    only_physics = physics_students - math_students
    only_one = math_students ^ physics_students

    print(f"\nAll students: {sorted(all_students)}")
    print(f"Both subjects: {sorted(both_subjects)}")
    print(f"Only Mathematics: {sorted(only_math)}")
    print(f"Only Physics: {sorted(only_physics)}")
    print(f"Only one subject: {sorted(only_one)}")
    print(f"Total distinct students: {len(all_students)}")