
history = []


# Calculator functions

def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract two numbers."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def power(a, b):
    """Calculate the power of two numbers."""
    return a ** b


def percentage(a, b):
    """Calculate what percentage a is of b."""
    if b == 0:
        raise ValueError("Cannot calculate percentage using zero.")
    return (a / b) * 100


# Unit Converter functions

def km_to_miles(km):
    """Convert kilometers to miles."""
    return km * 0.621371


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * 2.20462


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32

1
def cm_to_inches(cm):
    """Convert centimeters to inches."""
    return cm / 2.54


def pkr_to_usd(pkr, rate):
    """Convert Pakistani Rupees to US Dollars."""
    if rate <= 0:
        raise ValueError("Exchange rate must be greater than zero.")
    return pkr / rate


def save_result(result):
    """Save the latest 10 results."""
    history.append(result)

    if len(history) > 10:
        history.pop(0)


def show_calculator():
    """Display calculator operations."""
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Percentage")

    operation = input("Choose operation: ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if operation == "1":
            result = add(num1, num2)
        elif operation == "2":
            result = subtract(num1, num2)
        elif operation == "3":
            result = multiply(num1, num2)
        elif operation == "4":
            result = divide(num1, num2)
        elif operation == "5":
            result = power(num1, num2)
        elif operation == "6":
            result = percentage(num1, num2)
        else:
            print("Invalid operation!")
            return

        print("Result:", result)
        save_result(result)

    except ValueError as error:
        print("Invalid input:", error)


def show_converter():
    """Display unit conversion options."""
    print("\n===== UNIT CONVERTER =====")
    print("1. KM to Miles")
    print("2. KG to Pounds")
    print("3. Celsius to Fahrenheit")
    print("4. CM to Inches")
    print("5. PKR to USD")

    conversion = input("Choose conversion: ")

    try:
        value = float(input("Enter value: "))

        if conversion == "1":
            result = km_to_miles(value)
        elif conversion == "2":
            result = kg_to_pounds(value)
        elif conversion == "3":
            result = celsius_to_fahrenheit(value)
        elif conversion == "4":
            result = cm_to_inches(value)
        elif conversion == "5":
            rate = float(input("Enter USD exchange rate in PKR: "))
            result = pkr_to_usd(value, rate)
        else:
            print("Invalid conversion!")
            return

        print("Result:", result)
        save_result(result)

    except ValueError as error:
        print("Invalid input:", error)


def show_history():
    """Display the last 10 results."""
    print("\n===== HISTORY =====")

    if not history:
        print("No history available.")
    else:
        for result in history:
            print(result)


def main():
    """Run the main menu."""
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. History")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_calculator()

        elif choice == "2":
            show_converter()

        elif choice == "3":
            show_history()

        elif choice == "4":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please enter 1 to 4.")


if __name__ == '__main__':
    main()
