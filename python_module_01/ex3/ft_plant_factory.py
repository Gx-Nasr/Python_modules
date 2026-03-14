class Plant:
    """A class used to represent a Plant in the garden ecosystem,"""
    """ and count the numbers of plants"""
    count = 0

    def __init__(self, name: str, height: int, p_age: int) -> None:
        """Initialize the plant with a name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.p_age = p_age
        Plant.count += 1
        print(f"Created: {self.name} ({self.height}cm, {self.p_age} days)")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    Plant("Rose", 25, 30)
    Plant("Oak", 200, 365)
    Plant("Cactus", 5, 90)
    Plant("Sunflower", 80, 45)
    Plant("Fern", 15, 120)
    print(f"\nTotal plants created: {Plant.count}")
