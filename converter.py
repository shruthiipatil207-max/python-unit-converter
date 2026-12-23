"""A beginner-friendly command-line unit converter."""

LENGTH_TO_METRES = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "inch": 0.0254,
}

WEIGHT_TO_KG = {
    "kg": 1.0,
    "g": 0.001,
    "lb": 0.45359237,
}

TEMPERATURE_UNITS = {"c", "f", "k"}


def convert_length(value, from_unit, to_unit):
    """Convert a length between km, m, cm, and inch."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit not in LENGTH_TO_METRES:
        raise ValueError(f"Unknown length unit: {from_unit}")
    if to_unit not in LENGTH_TO_METRES:
        raise ValueError(f"Unknown length unit: {to_unit}")

    metres = value * LENGTH_TO_METRES[from_unit]
    return metres / LENGTH_TO_METRES[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert a weight between kg, g, and lb."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit not in WEIGHT_TO_KG:
        raise ValueError(f"Unknown weight unit: {from_unit}")
    if to_unit not in WEIGHT_TO_KG:
        raise ValueError(f"Unknown weight unit: {to_unit}")

    kilograms = value * WEIGHT_TO_KG[from_unit]
    return kilograms / WEIGHT_TO_KG[to_unit]


def celsius_to_kelvin(value):
    """Convert Celsius to Kelvin."""
    return value + 273.15


def fahrenheit_to_kelvin(value):
    """Convert Fahrenheit to Kelvin."""
    return (value - 32) * 5 / 9 + 273.15


def kelvin_to_celsius(value):
    """Convert Kelvin to Celsius."""
    return value - 273.15


def kelvin_to_fahrenheit(value):
    """Convert Kelvin to Fahrenheit."""
    return (value - 273.15) * 9 / 5 + 32


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K)."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit not in TEMPERATURE_UNITS:
        raise ValueError(f"Unknown temperature unit: {from_unit}")
    if to_unit not in TEMPERATURE_UNITS:
        raise ValueError(f"Unknown temperature unit: {to_unit}")

    # Convert the input to Kelvin first, so absolute zero can be checked.
    if from_unit == "c":
        kelvin = celsius_to_kelvin(value)
    elif from_unit == "f":
        kelvin = fahrenheit_to_kelvin(value)
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")

    if to_unit == "k":
        return kelvin
    if to_unit == "c":
        return kelvin_to_celsius(kelvin)
    return kelvin_to_fahrenheit(kelvin)


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number (for example, 12 or 3.5).")


def get_unit(prompt):
    """Read a unit and reject an empty answer."""
    while True:
        unit = input(prompt).strip()
        if unit:
            return unit
        print("Unit cannot be empty. Please try again.")


def run_converter():
    """Run the interactive menu until the user chooses to quit."""
    print("=== Unit Converter ===")
    while True:
        print("\nChoose a category:")
        print("1. Length (km, m, cm, inch)")
        print("2. Weight (kg, g, lb)")
        print("3. Temperature (C, F, K)")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Goodbye!")
            break
        if choice not in {"1", "2", "3"}:
            print("Invalid menu choice. Please choose 1, 2, 3, or 4.")
            continue

        value = get_number("Enter the value: ")
        from_unit = get_unit("Convert from unit: ")
        to_unit = get_unit("Convert to unit: ")

        try:
            if choice == "1":
                result = convert_length(value, from_unit, to_unit)
            elif choice == "2":
                result = convert_weight(value, from_unit, to_unit)
            else:
                result = convert_temperature(value, from_unit, to_unit)

            print(f"{value:g} {from_unit} = {result:.4f} {to_unit}")
        except ValueError as error:
            print(f"Conversion error: {error}")

        again = input("\nWould you like to convert again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Goodbye!")
            break


if __name__ == "__main__":
    run_converter()
