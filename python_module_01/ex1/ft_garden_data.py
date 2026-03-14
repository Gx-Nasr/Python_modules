class Plant:
    """A class used to represent a Plant in the garden ecosystem."""
    def __init__(self, name: str, height: int, age: int):
        """Initialize the plant with a name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.age = age

        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
