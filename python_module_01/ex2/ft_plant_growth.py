class Plant:
    """A class used to represent a Plant in the garden ecosystem."""
    def __init__(self, name: str, height: int, p_age: int) -> None:
        """Initialize the plant with a name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.p_age = p_age

    def grow(self) -> None:
        """ + 1 to height"""
        self.height += 1

    def age(self) -> None:
        """ + 1 to age"""
        self.p_age += 1

    def get_info(self) -> str:
        """ return resulte str"""
        return (f"{self.name}: {self.height}cm, {self.p_age} days old")


if __name__ == "__main__":
    print("=== Day 1 ===")
    rose = Plant("Rose", 25, 30)
    print(rose.get_info())
    print("=== Day 7 ===")
    i = 0
    while i < 6:
        rose.grow()
        rose.age()
        i += 1
    print(rose.get_info())
    print(f"Growth this week: +{i}cm")
