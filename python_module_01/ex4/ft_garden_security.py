class SecurePlant:
    """Represents a plant with private attributes and security checks."""
    def __init__(self, name, height, age):
        """
        Initialize the plant with a name, height in cm, and age in days.
        Uses setters to ensure data validity from the start.
        """
        self.name = name
        self.__height = 0
        self.__age = 0

        print(f"Plant created: {self.name}")
        self.set_height(height)
        self.set_age(age)

    def set_height(self, value):
        """
        Set the height of the plant.
        Rejects negative values and prints a security warning.
        """
        if value < 0:
            print(f"Invalid operation attempted: height {value}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = value
            print(f"Height updated: {value}cm [OK]")

    def set_age(self, value):
        """
        Set the age of the plant.
        Rejects negative values and prints a security warning.
        """
        if value < 0:
            print(f"Invalid operation attempted: age {value} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__age = value
            print(f"Age updated: {value} days [OK]")

    def get_height(self):
        """Return the private height attribute."""
        return self.__height

    def get_age(self):
        """Return the private age attribute."""
        return self.__age

    def str_pr(self):
        """Return a string representation of the plant status."""
        return (f"Current plant: {self.name} "
                f"({self.get_height()}cm, {self.get_age()} days)")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    p = SecurePlant("Rose", 25, 30)
    print()
    p.set_height(-5)
    print()
    print(p.str_pr())
