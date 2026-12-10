def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


while True:

    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("Choose an Number between (1-5): ")

    if choice == "5":
        print("Thank you for using Calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Please select a valid number")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = addition(num1, num2)

        elif choice == "2":
            result = subtraction(num1, num2)

        elif choice == "3":
            result = multiplication(num1, num2)

        elif choice == "4":
            result = division(num1, num2)

        print("Result:", result)

    except ValueError:
        print("Invalid input! Please enter numbers only.")
