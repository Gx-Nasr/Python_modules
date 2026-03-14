class GardenError(Exception):
    """Base exception for all garden errors."""
    pass


class PlantError(GardenError):
    """Exception for plant-related issues."""
    pass


class WaterError(GardenError):
    """Exception for water-related issues."""
    pass


def test_custom_errors():
    """Tests the hierarchy and catching of custom exceptions."""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as x:
        print(f"Caught PlantError: {x}\n")

    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as x:
        print(f"Caught WaterError: {x}\n")

    print("Testing catching all garden errors...")

    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as x:
        print(f"Caught a garden error: {x}")

    try:
        raise PlantError("Not enough water in the tank!")
    except GardenError as x:
        print(f"Caught a garden error: {x}")

    print("\nAll custom error types work correctly!")


test_custom_errors()
