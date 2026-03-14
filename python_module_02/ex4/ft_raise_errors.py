def check_plant_health(plant_name, water_level, sunlight_hours):
    """Validates plant metrics and raises ValueError for invalid inputs."""
    if (plant_name == ""):
        raise ValueError("Error: Plant name cannot be empty!\n")

    if (water_level < 1):
        raise ValueError(f"Error: Water level {water_level}"
                         f" is too low (min 1)\n")

    if (water_level > 10):
        raise ValueError(f"Error: Water level {water_level}"
                         f" is too high (max 10)\n")

    if (sunlight_hours < 2):
        raise ValueError(f"Error: Sunlight hours {sunlight_hours}"
                         f" is too low (min 2)\n")

    if (sunlight_hours > 12):
        raise ValueError(f"Error: Sunlight hours {sunlight_hours}"
                         f" is too high (max 10)\n")

    print(f"Plant '{plant_name}' is healthy!\n")


def test_plant_checks():
    """Runs tests for plant health validation logic."""
    print("=== Garden Plant Health Checker ===\n")

    print("Testing good values...")
    try:
        check_plant_health("tomato", 6, 8)
    except ValueError as x:
        print(x)

    print("Testing empty plant name...")
    try:
        check_plant_health("", 6, 8)
    except ValueError as x:
        print(x)

    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 6)
    except ValueError as x:
        print(x)

    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 6, 0)
    except ValueError as x:
        print(x)

    print("All error raising tests completed!")


test_plant_checks()
