# Interactive Calculator & Unit Converter

# Input Validation
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic Operations
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit Conversion Operations
def km_to_miles(km):
    return km * 0.621371
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32
def kg_to_pounds(kg):
    return kg * 2.20462


# Unit Converter Menu
def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose a conversion (1-4): ").strip()

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print(f"{km} km = {km_to_miles(km):.3f} miles")

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            fahrenheit = celsius_to_fahrenheit(celsius)
            print(f"{celsius}°C = {fahrenheit:.2f}°F")

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print(f"{kg} kg = {kg_to_pounds(kg):.3f} pounds")

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1-4.")


# Main Calculator Menu
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice in ("1", "2", "3", "4"):
            a = read_number("Enter the first number: ")
            b = read_number("Enter the second number: ")

            if choice == "1":
                result = add(a, b)
            elif choice == "2":
                result = subtract(a, b)
            elif choice == "3":
                result = multiply(a, b)
            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            unit_converter()

        elif choice == "6":
            print("Thank you for using the calculator. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-6.")

if __name__ == "__main__":
    main()
