class Plant:
    """Represents a basic plant with a name and height."""
    def __init__(self, name: str, height: int):
        """Initialize the plant with a name, height in cm."""
        self.name = name
        self.height = height

    def grow(self) -> None:
        """Increase the plant's height by 1cm."""
        self.height += 1
        print(f"{self.name} grew 1cm")

    def describe(self) -> str:
        """Return a string description of the plant."""
        return f"{self.name}: {self.height}cm"

    def get_type_name(self) -> str:
        return "regular"

    def get_bonus(self) -> int:
        return 0


class FloweringPlant(Plant):
    """Represents a plant that has flowers of a specific color."""
    def __init__(self, name: str, height: int, flower_color: str):
        """Initialize a flowering plant with name, height, and flower color."""
        super().__init__(name, height)
        self.flower_color = flower_color

    def describe(self) -> str:
        """Return a description including the flower color"""
        """and blooming status."""
        return (f"{self.name}: {self.height}cm, {self.flower_color} flowers "
                f"(blooming)")

    def get_type_name(self) -> str:
        return "flowering"

    def get_bonus(self) -> int:
        return 0


class PrizeFlower(FloweringPlant):
    """Represents a high-value flower that awards extra points."""
    def __init__(
            self, name: str, height: int, flower_color: str, prize_points: int
            ):
        """Initialize a prize flower with points."""
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points

    def describe(self) -> str:
        return f"{super().describe()}, Prize points: {self.prize_points}"

    def get_type_name(self) -> str:
        return "prize_flower"

    def get_bonus(self) -> int:
        return self.prize_points


class GardenManager:
    """Manages a garden, its plants, and tracks global garden count."""
    count = 0

    class GardenStats:
        """Tracks the number of plants added and total growth in a garden."""
        def __init__(self):
            """Initialize stats with zero plants and growth."""
            self.plants = 0
            self.growth = 0

        def get_report(self) -> str:
            """Return a summary of the garden stats."""
            return (f"Plants added: {self.plants}, "
                    f"Total growth: {self.growth}cm")

    def __init__(self, owner):
        """Initialize the garden manager for a specific owner."""
        self.owner = owner
        self.plants = []
        self.stats = GardenManager.GardenStats()
        GardenManager.count += 1

    @classmethod
    def create_garden_network(cls):
        """Class method to show total gardens managed."""
        print(f"Total gardens managed: {cls.count}")

    @staticmethod
    def validate_plant_data(height: int) -> bool:
        """Static method to validate plant height."""
        return height > 0

    def add_plant(self, plant: Plant):
        """Add a plant to the garden and update statistics."""
        self.plants.append(plant)
        self.stats.plants += 1
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_plants(self) -> None:
        """Make all plants in the garden grow by 1cm."""
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            self.stats.growth += 1

    def generate_report(self) -> None:
        """Generate and print a detailed report of the garden."""
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant.describe()}")
        print()
        print(self.stats.get_report())

        regular = 0
        flower = 0
        prize_flower = 0
        for plant in self.plants:
            p_type = plant.get_type_name()
            if p_type == "prize_flower":
                prize_flower += 1
            elif p_type == "flowering":
                flower += 1
            else:
                regular += 1

        print(f"Plant types: {regular} regular, {flower} flowering, "
              f"{prize_flower} prize flowers")

    def validation(self) -> str:
        """Validate that all plants have a valid"""
        """ integer height greater than zero."""
        for plant in self.plants:
            if not GardenManager.validate_plant_data(plant.height):
                return "False"
        return "True"

    def calculate_score(self):
        """Calculate the total score of the garden based"""
        """ on plant heights and bonuses."""
        total = 0
        for plant in self.plants:
            total += plant.height + 10 + plant.get_bonus()
        return total


if __name__ == "__main__":
    print("=== Garden Management System Demo ===\n")
    owner = GardenManager("Alice")
    oak = Plant("Oak Tree", 100)
    owner.add_plant(oak)

    rose = FloweringPlant("Rose", 25, "red")
    owner.add_plant(rose)

    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)
    owner.add_plant(sunflower)

    print()
    owner.grow_plants()
    print()
    owner.generate_report()
    print(f"\nHeight validation test: {owner.validation()}")

    bob = GardenManager("Bob")
    bob.plants.append(Plant("Tree", 82))
    print(f"Garden scores - {owner.owner}: {owner.calculate_score()},"
          f" {bob.owner}: {bob.calculate_score()}")
    GardenManager.create_garden_network()
