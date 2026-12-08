# Validate positive salary, loan amount and installment count, calculate the monthly installment and approve applicants aged 18 to 65 with a salary of at least R$ 1500 and monthly installments not exceeding 30% of their salary. Use logical operators, a conditional expression for approval status and independent conditionals to display all rejection reasons.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))
loan_amount = float(input("Enter the loan amount: "))
installments = int(input("Enter the number of installments: "))

if salary <= 0 or loan_amount <= 0 or installments <= 0:
    print("\nError: Invalid values")
else:
    installment_amount = loan_amount / installments
    limit = salary * (30 / 100)

    approved = 18 <= age <= 65 and salary >= 1500 and installment_amount <= limit

    status = "Approved" if approved else "Rejected"

    print(f"\nApplicant: {name}")
    print(f"Installment amount: R$ {installment_amount:.2f}")
    print(f"Monthly limit: R$ {limit:.2f}")
    print(f"Status: {status}")

    if not approved:
        print("\nReasons:")

        if 18 > age or age > 65:
            print("Age outside the permitted range")

        if salary < 1500:
            print("Salary below the minimum requirement")

        if installment_amount > limit:
            print("Installment exceeds the permitted limit\n")