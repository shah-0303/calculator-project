# main.py

from calculator_funtion import add, subtract, multiply, divide
from history import save_history, show_history
from validation import get_number
from database import login


# Login System
print("===== Login System =====")

attempts = 3

while attempts > 0:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if login(username, password):
        print("Login Successful!")
        break

    else:
        attempts -= 1
        print("Invalid username or password")

        if attempts == 0:
            print("Account blocked!")
            exit()

        print("Attempts left:", attempts)


# Calculator System
while True:
    print("\n===== Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Show History")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        # Exit
        if choice == 6:
            print("Thank you for using calculator!")
            break

        # Show History
        elif choice == 5:
            show_history()
            continue

        # Invalid Choice
        elif choice not in [1, 2, 3, 4]:
            print("Invalid choice!")
            continue

        # Input
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        # Addition
        if choice == 1:
            result = add(num1, num2)
            operation = f"{num1} + {num2} = {result}"

        # Subtraction
        elif choice == 2:
            result = subtract(num1, num2)
            operation = f"{num1} - {num2} = {result}"

        # Multiplication
        elif choice == 3:
            result = multiply(num1, num2)
            operation = f"{num1} * {num2} = {result}"

        # Division
        elif choice == 4:
            try:
                result = divide(num1, num2)
                operation = f"{num1} / {num2} = {result}"

            except ZeroDivisionError:
                print("Cannot divide by zero!")
                continue

        print("Result:", result)

        # Save History
        save_history(operation)

    except ValueError:
        print("Invalid input!")