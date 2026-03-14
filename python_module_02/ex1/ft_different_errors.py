def garden_operations():
    """Demos various common Python exceptions."""
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")

    print("Testing ZeroDivisionError...")
    try:
        1/0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")

    print("Testing FileNotFoundError...")
    try:
        open("missing.txt", "r")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'\n")

    print("Testing KeyError...")
    try:
        plant = {"name": "Tomato"}
        print(plant["missing_plant"])
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'\n")


def test_error_types():
    """Executes the error type demo and multiple exception handling."""
    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    print("Testing multiple errors together...")
    try:
        int("abc")
    except (ValueError, ZeroDivisionError, KeyError):
        print("Caught an error, but program continues!\n")
    print("All error types tested successfully!")


test_error_types()
