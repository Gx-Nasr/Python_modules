class GardenError(Exception):
    """Base class for garden exceptions."""
    pass


class PlantError(GardenError):
    """Raised for plant-specific issues."""
    pass


class WaterError(GardenError):
    """Raised for water-specific issues."""
    pass


class GardenManager:
    """Class to manage plants and garden tasks."""
    def __init__(self):
        """Starts with an empty plant list."""
        self.plant_list = []

    def add_plant(self, plant_name):
        """Adds a plant if the name is valid."""
        try:
            if (plant_name == ""):
                raise ValueError("Error: Plant name cannot be empty!")
            self.plant_list.append(plant_name)
            print(f"Added {plant_name} successfully")
        except ValueError:
            print("Error adding plant: Plant name cannot be empty!")

    def water_plants(self):
        """Waters plants and handles cleanup."""
        print("Opening watering system")
        try:
            for plant in self.plant_list:
                print("Watering " + plant + " - success")
        except TypeError:
            print("Error: Cannot water None - invalid plant!")
        finally:
            print("Closing watering system (cleanup)")

    def tank_error_test():
        """Tests recovery from a tank error."""
        try:
            raise GardenError("Not enough water in tank")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        print("System recovered and continuing...\n")

    def check_plant_health(plant_name, water_level, sunlight_hours):
        """Checks if plant metrics are in range."""
        if (plant_name == ""):
            raise ValueError("Error: Plant name cannot be empty!")

        if (water_level < 1):
            raise ValueError(f"Error checking {plant_name}: Water level "
                             f"{water_level} is too low (min 1)")

        if (water_level > 10):
            raise ValueError(f"Error checking {plant_name}: Water level "
                             f"{water_level} is too high (max 10)")

        if (sunlight_hours < 2):
            raise ValueError(f"Error checking {plant_name}: Sunlight hours "
                             f"{sunlight_hours} is too low (min 2)")

        if (sunlight_hours > 12):
            raise ValueError(f"Error checking {plant_name}: Sunlight hours "
                             f"{sunlight_hours} is too high (max 10)")

        print(f"{plant_name}: healthy (water: {water_level}, "
              f"sun: {sunlight_hours})")


if __name__ == "__main__":
    print("=== Garden Management System ===\n")
    owner = GardenManager()
    print("Adding plants to garden...")
    owner.add_plant("tomato")
    owner.add_plant("lettuce")
    owner.add_plant("")
    print()
    print("Watering plants...")
    owner.water_plants()
    print()
    print("Checking plant health...")
    status_data = [
        {"n": "tomato", "w": 5, "s": 8},
        {"n": "lettuce", "w": 15, "s": 6}
    ]
    try:
        for info in status_data:
            GardenManager.check_plant_health(info["n"], info["w"], info["s"])
    except ValueError as e:
        print(e)
    print("\nTesting error recovery...")
    GardenManager.tank_error_test()
    print("Garden management system test complete!")
