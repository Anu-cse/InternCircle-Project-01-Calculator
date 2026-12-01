# Interactive Calculator & Unit Converter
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

print("===== INTERACTIVE CALCULATOR =====")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Unit Converter")
print("6. Quit")

choice = input("Choose an option (1-6): ").strip()

if choice in ("1", "2", "3", "4"):
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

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
    print("Unit converter will be added next.")

elif choice == "6":
    print("Goodbye!")

else:
    print("Invalid choice!")
