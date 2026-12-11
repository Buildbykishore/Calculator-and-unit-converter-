
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    print("\n--- Basic Calculator ---")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("\n1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Choose operation: ")

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero.")
    else:
        print("Invalid operation!")


def km_to_miles():
    print("\n--- KM to Miles Converter ---")

    km = get_number("Enter distance in KM: ")
    miles = km * 0.621371

    print("Distance in Miles:", round(miles, 2))


def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")

    celsius = get_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32

    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


def currency_converter():
    print("\n--- Currency Converter ---")

    amount = get_number("Enter amount: ")
    source = input("From currency (e.g. INR): ").upper()
    target = input("To currency (e.g. USD): ").upper()

    rate = get_number(
        f"Enter exchange rate (1 {source} = ? {target}): "
    )

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    converted = amount * rate

    print(f"{amount:.2f} {source} = {converted:.2f} {target}")


# Main program
while True:

    print("\n==============================")
    print(" INTERACTIVE CALCULATOR")
    print("==============================")

    print("1. Basic Calculator")
    print("2. KM to Miles")
    print("3. Celsius to Fahrenheit")
    print("4. Currency Converter")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        calculator()

    elif choice == "2":
        km_to_miles()

    elif choice == "3":
        celsius_to_fahrenheit()

    elif choice == "4":
        currency_converter()

    elif choice == "5":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please select 1 to 5.")
  
