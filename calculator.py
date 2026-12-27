
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    print("\n--- Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    if choice in ["1", "2", "3", "4"]:
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", a / b)
    else:
        print("Invalid choice!")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Kilograms to Pounds")

    choice = input("Enter your choice: ")

    if choice == "1":
        km = get_number("Enter kilometers: ")
        print("Miles:", round(km * 0.621371, 2))

    elif choice == "2":
        celsius = get_number("Enter temperature in Celsius: ")
        print("Fahrenheit:", round((celsius * 9 / 5) + 32, 2))

    elif choice == "3":
        kg = get_number("Enter weight in kilograms: ")
        print("Pounds:", round(kg * 2.20462, 2))

    else:
        print("Invalid conversion choice!")


def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            print("Thank you! Have a nice day.")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
