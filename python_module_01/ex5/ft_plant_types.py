class Plant:
    """A class used to represent a Plant in the garden ecosystem."""
    def __init__(self, name: str, height: int, age: int):
        """Initialize the plant with a name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """flower class"""
    def __init__(self, color: str, name: str, height: int, age: int):
        """Initialize the plant with a name, height in
          cm, and age in days, and color."""
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    """Tree class"""
    def __init__(self, trunk_diameter: int, name: str, height: int, age: int):
        """Initialize the plant with a name, height in cm,
         and age in days, and trunk_diameter."""
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        x = int(self.trunk_diameter * 1.56)
        print(f"{self.name} provides {x} square meters of shade\n")


class Vegetable(Plant):
    """Vegetable class"""
    def __init__(
        self, harvest_season: str, nutritional_value: str, name: str,
        height: int, age: int
    ):
        """Initialize the plant with a name, height in cm,
          and age in days, and harvest_season,nutritional_value."""
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    print("=== Garden Plant Types ===\n")
    flower = Flower("red", "Rose", 25, 30)
    flower2 = Flower("blue", "bellflower", 20, 25)
    print(f"{flower.name} (Flower): {flower.height}cm, {flower.age} days, "
          f"{flower.color} color")
    flower.bloom()
    tree = Tree(50, "Oak", 500, 1825)
    tree2 = Tree(75, "cedar", 750, 2000)
    print(f"{tree.name} (Tree): {tree.height}cm, {tree.age} days,"
          f" {tree.trunk_diameter}cm diameter")
    tree.produce_shade()
    vegetable = Vegetable("summer", "vitamin C", "Tomato", 80, 90)
    vegetable2 = Vegetable("summer", "vitamin A", "Batata", 75, 110)
    print(f"{vegetable.name} (Vegetable): {vegetable.height}cm, "
          f"{vegetable.age} days, {vegetable.harvest_season}"
          f" harvest")
    print(f"{vegetable.name} is rich in {vegetable.nutritional_value}")
