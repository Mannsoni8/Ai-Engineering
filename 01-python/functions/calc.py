def calculator():
    while True:
        print("\n===== Python Calculator =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Exponentiation")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Calculator closed.")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            match choice:
                case "1":
                    result = num1 + num2
                case "2":
                    result = num1 - num2
                case "3":
                    result = num1 * num2
                case "4":
                    result = num1 / num2
                case "5":
                    result = num1 % num2
                case "6":
                    result = num1 ** num2

            print(f"Result: {result}")

        except ValueError:
            print("Please enter valid numbers.")

        except ZeroDivisionError:
            print("Cannot divide by zero.")


if __name__ == "__main__":
    calculator()