
# Command-Line Unit Converter

# Length Conversion Functions
def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def meters_to_feet(meters):
    return meters * 3.28084

def feet_to_meters(feet):
    return feet / 3.28084


# Weight Conversion Functions
def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462


# Temperature Conversion Functions
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def celsius_to_kelvin(c):
    return c + 273.15


# Input Validation
def get_number():
    while True:
        try:
            value = input("Enter value: ").strip()

            if value == "":
                print("Input cannot be empty!")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Enter a valid number.")


# Main Program
def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length Conversion")
        print("2. Weight Conversion")
        print("3. Temperature Conversion")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n1. Kilometers to Miles")
            print("2. Miles to Kilometers")
            print("3. Meters to Feet")
            print("4. Feet to Meters")

            option = input("Select option: ").strip()

            if option not in ("1", "2", "3", "4"):
                print("Invalid option!")
                continue

            value = get_number()

            if option == "1":
                result = km_to_miles(value)
                unit = "miles"
            elif option == "2":
                result = miles_to_km(value)
                unit = "km"
            elif option == "3":
                result = meters_to_feet(value)
                unit = "feet"
            else:
                result = feet_to_meters(value)
                unit = "meters"

        elif choice == "2":
            print("\n1. Kilograms to Pounds")
            print("2. Pounds to Kilograms")

            option = input("Select option: ").strip()

            if option not in ("1", "2"):
                print("Invalid option!")
                continue

            value = get_number()

            if option == "1":
                result = kg_to_pounds(value)
                unit = "pounds"
            else:
                result = pounds_to_kg(value)
                unit = "kg"

        elif choice == "3":
            print("\n1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            print("3. Celsius to Kelvin")

            option = input("Select option: ").strip()

            if option not in ("1", "2", "3"):
                print("Invalid option!")
                continue

            value = get_number()

            if option == "1":
                result = celsius_to_fahrenheit(value)
                unit = "Fahrenheit"
            elif option == "2":
                result = fahrenheit_to_celsius(value)
                unit = "Celsius"
            else:
                if value < -273.15:
                    print("Temperature below absolute zero!")
                    continue

                result = celsius_to_kelvin(value)
                unit = "Kelvin"

        elif choice == "4":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid menu choice!")
            continue

        print(f"Converted Result: {result:.2f} {unit}")


if __name__ == "__main__":
    main()
