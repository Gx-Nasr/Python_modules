# Python Learning Modules - Comprehensive Guide

Welcome to this extensive collection of Python learning modules! This repository contains 11 progressive modules designed to take you from Python basics to advanced concepts. Each module builds upon the previous one, covering essential programming concepts with practical examples.

## Table of Contents

1. [Module 00: Python Fundamentals](#module-00-python-fundamentals)
2. [Module 01: Object-Oriented Programming Basics](#module-01-object-oriented-programming-basics)
3. [Module 02: Exception Handling](#module-02-exception-handling)
4. [Module 03: Data Structures and Processing](#module-03-data-structures-and-processing)
5. [Module 04: File Input/Output](#module-04-file-inputoutput)
6. [Module 05: Advanced OOP and Design Patterns](#module-05-advanced-oop-and-design-patterns)
7. [Module 06: Modules and Packages](#module-06-modules-and-packages)
8. [Module 07: Advanced OOP Patterns](#module-07-advanced-oop-patterns)
9. [Module 08: Environment and Package Management](#module-08-environment-and-package-management)
10. [Modules 09-10: Future Extensions](#modules-09-10-future-extensions)

---

## Module 00: Python Fundamentals

This module introduces the core building blocks of Python programming.

### Key Concepts Covered:
- **Functions**: Defining and calling functions
- **Input/Output**: Reading user input and displaying output
- **Variables and Data Types**: Basic data manipulation
- **Conditional Statements**: if/elif/else logic
- **Loops**: for and while loops, iteration
- **Recursion**: Recursive function calls
- **Strings**: String manipulation and formatting

### Code Example - Basic Function:
```python
def ft_hello_garden():
    print("Hello, Garden Community!")
```

### Code Example - Conditional Logic:
```python
def ft_plant_age():
    days = int(input("Enter plant age in days: "))
    if (days > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
```

### Code Example - Loops:
```python
def ft_count_harvest_iterative():
    days = int(input("Days until harvest: "))
    i = 1
    while i <= days:
        print("Day", i)
        i += 1
    print("Harvest time!")
```

### Code Example - Recursion:
```python
def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    i = 1

    def ft_recursive(nb, i):
        if i <= nb:
            print("Day", i)
            ft_recursive(nb, i + 1)
    ft_recursive(days, i)
    print("Harvest time!")
```

### Flow Diagram:
```mermaid
graph TD
    A[Start Program] --> B[Define Functions]
    B --> C[Get User Input]
    C --> D{Condition Check}
    D -->|True| E[Execute Action]
    D -->|False| F[Alternative Action]
    E --> G[Loop/Recursion]
    F --> G
    G --> H[Output Result]
    H --> I[End Program]
```

---

## Module 01: Object-Oriented Programming Basics

Building upon fundamentals, this module introduces object-oriented programming concepts.

### Key Concepts Covered:
- **Classes and Objects**: Creating custom data types
- **Instance Methods**: Object behavior
- **Class Variables**: Shared data across instances
- **Encapsulation**: Private attributes and access control
- **Inheritance**: Code reuse through parent-child relationships
- **Polymorphism**: Different behaviors for same interface

### Code Example - Basic Class:
```python
class Plant:
    """A class used to represent a Plant in the garden ecosystem."""
    def __init__(self, name: str, height: int, age: int):
        """Initialize the plant with a name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.age = age

        print(f"{self.name}: {self.height}cm, {self.age} days old")
```

### Code Example - Methods and Class Variables:
```python
class Plant:
    count = 0  # Class variable

    def __init__(self, name: str, height: int, p_age: int) -> None:
        self.name = name
        self.height = height
        self.p_age = p_age
        Plant.count += 1

    def grow(self) -> None:
        """ + 1 to height"""
        self.height += 1

    def age(self) -> None:
        """ + 1 to age"""
        self.p_age += 1
```

### Code Example - Encapsulation:
```python
class SecurePlant:
    def __init__(self, name, height, age):
        self.name = name
        self.__height = 0
        self.__age = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, value):
        if value < 0:
            print(f"Invalid operation: height {value}cm [REJECTED]")
        else:
            self.__height = value
            print(f"Height updated: {value}cm [OK]")
```

### Code Example - Inheritance:
```python
class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

class Flower(Plant):
    def __init__(self, color: str, name: str, height: int, age: int):
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully!\n")
```

### Class Hierarchy Diagram:
```mermaid
classDiagram
    Plant <|-- Flower
    Plant <|-- Tree
    Plant <|-- Vegetable
    Plant : +str name
    Plant : +int height
    Plant : +int age
    Plant : +__init__(name, height, age)
    Plant : +get_info()
    Flower : +str color
    Flower : +bloom()
    Tree : +int trunk_diameter
    Tree : +produce_shade()
    Vegetable : +str harvest_season
    Vegetable : +str nutritional_value
```

---

## Module 02: Exception Handling

Learn to handle errors gracefully and make programs more robust.

### Key Concepts Covered:
- **Try/Except Blocks**: Catching and handling exceptions
- **Different Exception Types**: ValueError, ZeroDivisionError, FileNotFoundError, KeyError
- **Custom Exceptions**: Creating application-specific errors
- **Finally Block**: Cleanup code that always runs
- **Raising Exceptions**: Throwing errors when conditions aren't met

### Code Example - Basic Exception Handling:
```python
def check_temperature(temp_str):
    try:
        x = int(temp_str)
        if x < 0:
            print(f"Error: {x}°C is too cold")
        elif x > 40:
            print(f"Error: {x}°C is too hot")
        else:
            print(f"Temperature {x}°C is perfect!")
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
```

### Code Example - Custom Exceptions:
```python
class GardenError(Exception):
    """Base exception for all garden errors."""
    pass

class PlantError(GardenError):
    """Exception for plant-related issues."""
    pass

class WaterError(GardenError):
    """Exception for water-related issues."""
    pass

# Usage
try:
    raise PlantError("The tomato plant is wilting!")
except PlantError as x:
    print(f"Caught PlantError: {x}")
```

### Code Example - Finally Block:
```python
def water_plants(plant_list):
    print("Opening watering system")
    try:
        for plant in plant_list:
            print("Watering " + plant)
    except TypeError:
        print("Error: Cannot water None - invalid plant!")
    finally:
        print("Closing watering system (cleanup)")
```

### Exception Flow Diagram:
```mermaid
flowchart TD
    A[Start Operation] --> B[Try Block]
    B --> C{Exception Occurs?}
    C -->|No| D[Continue Normal Flow]
    C -->|Yes| E[Exception Caught]
    E --> F[Handle Exception]
    F --> G[Finally Block]
    D --> G
    G --> H[End Operation]
```

---

## Module 03: Data Structures and Processing

Master Python's built-in data structures and processing techniques.

### Key Concepts Covered:
- **Command Line Arguments**: Processing sys.argv
- **Lists**: Dynamic arrays and list operations
- **Tuples**: Immutable sequences
- **Sets**: Unordered collections with unique elements
- **Dictionaries**: Key-value data structures
- **Comprehensions**: List, dict, and set comprehensions
- **Generators**: Memory-efficient iterators

### Code Example - Command Line Processing:
```python
import sys

if len(sys.argv) > 1:
    total = 0
    scores = []
    for arg in sys.argv[1:]:
        try:
            score = int(arg)
            scores.append(score)
        except ValueError:
            print(f"Invalid score: {arg}")
    
    total = sum(scores)
    print(f"Total score: {total}")
    print(f"Average score: {total/len(scores)}")
```

### Code Example - Set Operations:
```python
alice = {'first_kill', 'level_10', 'treasure_hunter'}
bob = {'first_kill', 'level_10', 'boss_slayer'}

common = alice.intersection(bob)
unique_alice = alice.difference(bob)
all_achievements = alice.union(bob)

print(f"Common achievements: {common}")
print(f"Alice's unique: {unique_alice}")
print(f"All achievements: {all_achievements}")
```

### Code Example - Dictionary Processing:
```python
inventory = {
    "sword": {"type": "weapon", "rarity": "rare", "quantity": 1, "price": 500},
    "potion": {"type": "consumable", "rarity": "common", "quantity": 5, "price": 50}
}

total_value = 0
for item, info in inventory.items():
    total_value += info['quantity'] * info['price']
    print(f"{item}: {info['quantity']}x @ {info['price']} gold")

print(f"Total inventory value: {total_value} gold")
```

### Code Example - List Comprehensions:
```python
players = {
    "alice": {"score": 2300, "active": True},
    "bob": {"score": 1800, "active": True},
    "charlie": {"score": 2150, "active": False}
}

high_scores = [name for name, data in players.items() if data["score"] > 2000]
active_players = [name for name, data in players.items() if data["active"]]

print(f"High scorers: {high_scores}")
print(f"Active players: {active_players}")
```

### Code Example - Generators:
```python
def game_events(num_events):
    players = ["alice", "bob", "charlie"]
    actions = ["killed monster", "found treasure", "leveled up"]
    
    for i in range(1, num_events + 1):
        player = players[i % len(players)]
        action = actions[i % len(actions)]
        yield f"Event {i}: {player} {action}"

# Process events without loading all into memory
for event in game_events(1000):
    print(event)
    # Process one at a time
```

### Data Structure Relationships:
```mermaid
graph TD
    A[Data Structures] --> B[Lists - Ordered, Mutable]
    A --> C[Tuples - Ordered, Immutable]
    A --> D[Sets - Unordered, Unique]
    A --> E[Dictionaries - Key-Value Pairs]
    B --> F[Comprehensions]
    C --> F
    D --> F
    E --> F
    F --> G[Generators - Memory Efficient]
```

---

## Module 04: File Input/Output

Learn to read from and write to files, handle file system operations.

### Key Concepts Covered:
- **File Reading**: Opening and reading file contents
- **File Writing**: Creating and writing to files
- **Context Managers**: Using `with` statement for automatic cleanup
- **Standard Streams**: stdin, stdout, stderr
- **Exception Handling**: File operation errors

### Code Example - Reading Files:
```python
try:
    with open("ancient_fragment.txt", "r") as file:
        content = file.read()
        print("File contents:")
        print(content)
except FileNotFoundError:
    print("Error: File not found")
```

### Code Example - Writing Files:
```python
with open("new_discovery.txt", "w") as file:
    content = """{[}ENTRY 001{]} New quantum algorithm discovered
{[}ENTRY 002{]} Efficiency increased by 347%
{[}ENTRY 003{]} Archived by Data Archivist"""
    file.write(content)
    print("Data archived successfully")
```

### Code Example - Standard Streams:
```python
import sys

# Writing to stdout
sys.stdout.write("Standard output message\n")

# Writing to stderr
sys.stderr.write("Error message to stderr\n")

# Reading from stdin
user_input = input("Enter your response: ")
print(f"You entered: {user_input}")
```

### File I/O Flow:
```mermaid
flowchart TD
    A[Program Start] --> B[Open File]
    B --> C{Operation Type}
    C -->|Read| D[Read Content]
    C -->|Write| E[Write Content]
    D --> F[Process Data]
    E --> F
    F --> G[Close File]
    G --> H[End Program]
    B --> I{Error?}
    I -->|Yes| J[Handle Exception]
    J --> H
```

---

## Module 05: Advanced OOP and Design Patterns

Explore advanced object-oriented concepts and design patterns.

### Key Concepts Covered:
- **Abstract Classes**: Base classes with abstract methods
- **Interfaces/Protocols**: Defining contracts for classes
- **Polymorphism**: Different implementations of same interface
- **Design Patterns**: Strategy, Factory, Pipeline patterns

### Code Example - Abstract Classes:
```python
from abc import ABC, abstractmethod

class DataProcessor(ABC):
    @abstractmethod
    def process(self, data) -> str:
        pass

    @abstractmethod
    def validate(self, data) -> bool:
        pass

class NumericProcessor(DataProcessor):
    def process(self, data) -> str:
        if self.validate(data):
            total = sum(data)
            avg = total / len(data)
            return f"Sum: {total}, Average: {avg}"
        return "Invalid data"

    def validate(self, data) -> bool:
        return all(isinstance(x, (int, float)) for x in data)
```

### Code Example - Strategy Pattern:
```python
from abc import ABC, abstractmethod

class GameStrategy(ABC):
    @abstractmethod
    def get_strategy_name(self) -> str:
        pass

    @abstractmethod
    def prioritize_targets(self, targets: list) -> str:
        pass

class AggressiveStrategy(GameStrategy):
    def get_strategy_name(self) -> str:
        return "Aggressive"

    def prioritize_targets(self, targets: list) -> str:
        # Attack strongest first
        return max(targets, key=len)  # Simple heuristic

class DefensiveStrategy(GameStrategy):
    def get_strategy_name(self) -> str:
        return "Defensive"

    def prioritize_targets(self, targets: list) -> str:
        # Attack weakest first
        return min(targets, key=len)
```

### Design Patterns Overview:
```mermaid
classDiagram
    DataProcessor <|.. NumericProcessor
    DataProcessor <|.. LogProcessor
    DataProcessor : +process()
    DataProcessor : +validate()
    NumericProcessor : +process()
    NumericProcessor : +validate()
    LogProcessor : +process()
    LogProcessor : +validate()
    
    GameStrategy <|.. AggressiveStrategy
    GameStrategy <|.. DefensiveStrategy
    GameStrategy : +get_strategy_name()
    GameStrategy : +prioritize_targets()
```

---

## Module 06: Modules and Packages

Learn how to organize code into reusable modules and packages.

### Key Concepts Covered:
- **Import Statements**: Different ways to import modules
- **Packages**: Organizing modules in directories
- **__init__.py**: Package initialization
- **Absolute vs Relative Imports**: Import path resolution
- **Circular Import Issues**: Avoiding import dependency problems

### Code Example - Import Variations:
```python
# Method 1: Full module import
import alchemy.elements
result = alchemy.elements.create_fire()

# Method 2: Specific function import
from alchemy.elements import create_water
result = create_water()

# Method 3: Aliased import
from alchemy.potions import healing_potion as heal
result = heal()

# Method 4: Multiple imports
from alchemy.elements import create_fire, create_earth
result1 = create_fire()
result2 = create_earth()
```

### Code Example - Package Structure:
```
alchemy/
├── __init__.py          # Package initialization
├── elements.py          # Element creation functions
├── potions.py           # Potion creation functions
└── grimoire/
    ├── __init__.py
    ├── validator.py     # Validation functions
    └── spellbook.py     # Spell recording
```

### Code Example - __init__.py Control:
```python
# alchemy/__init__.py
from .elements import create_fire, create_water

__version__ = "1.0.0"
__author__ = "Master Pythonicus"

# Only selected functions are exposed at package level
```

### Import Resolution Flow:
```mermaid
flowchart TD
    A[import statement] --> B{Package?}
    B -->|Yes| C[Check __init__.py]
    B -->|No| D[Direct module import]
    C --> E{Exposed in __init__.py?}
    E -->|Yes| F[Import successful]
    E -->|No| G[AttributeError]
    D --> H[Load module]
    H --> I{Dependencies resolved?}
    I -->|Yes| F
    I -->|No| J[Circular import error]
```

---

## Module 07: Advanced OOP Patterns

Master complex object-oriented programming techniques.

### Key Concepts Covered:
- **Multiple Inheritance**: Classes inheriting from multiple parents
- **Mixins**: Small classes providing specific functionality
- **Abstract Base Classes**: Defining interfaces
- **Factory Pattern**: Object creation abstraction
- **Strategy Pattern**: Algorithm selection at runtime

### Code Example - Multiple Inheritance:
```python
class Card:
    def __init__(self, name, cost, rarity):
        self.name = name
        self.cost = cost
        self.rarity = rarity

class Combatable:
    def attack(self, target):
        return f"Attacking {target}"
    
    def defend(self, damage):
        return f"Defending against {damage} damage"

class Magical:
    def cast_spell(self, spell_name, targets):
        return f"Casting {spell_name} on {targets}"
    
    def channel_mana(self, amount):
        return f"Channeling {amount} mana"

# Multiple inheritance combining abilities
class EliteCard(Card, Combatable, Magical):
    def __init__(self, name, cost, rarity, attack, defense, magic):
        super().__init__(name, cost, rarity)
        self.attack_power = attack
        self.defense_power = defense
        self.magic_power = magic
```

### Code Example - Factory Pattern:
```python
from abc import ABC, abstractmethod

class CardFactory(ABC):
    @abstractmethod
    def create_card(self, card_type, **kwargs):
        pass

class FantasyCardFactory(CardFactory):
    def create_card(self, card_type, **kwargs):
        if card_type == "creature":
            return CreatureCard(**kwargs)
        elif card_type == "spell":
            return SpellCard(**kwargs)
        elif card_type == "artifact":
            return ArtifactCard(**kwargs)
        else:
            raise ValueError(f"Unknown card type: {card_type}")

# Usage
factory = FantasyCardFactory()
dragon = factory.create_card("creature", name="Dragon", attack=5, defense=5)
fireball = factory.create_card("spell", name="Fireball", damage=3)
```

### Advanced OOP Patterns:
```mermaid
classDiagram
    Card <|-- EliteCard
    Combatable <|-- EliteCard
    Magical <|-- EliteCard
    Card : +name
    Card : +cost
    Card : +rarity
    Combatable : +attack()
    Combatable : +defend()
    Magical : +cast_spell()
    Magical : +channel_mana()
    EliteCard : +attack_power
    EliteCard : +defense_power
    EliteCard : +magic_power
```

---

## Module 08: Environment and Package Management

Learn to manage Python environments and third-party packages.

### Key Concepts Covered:
- **Virtual Environments**: Isolated Python installations
- **Package Installation**: Using pip and other tools
- **Environment Detection**: Checking current environment
- **Dependency Management**: Managing package requirements

### Code Example - Virtual Environment Detection:
```python
import sys
import os
import site

if sys.prefix == sys.base_prefix:
    print("WARNING: You're in the global environment!")
    print("Create a virtual environment:")
    print("python -m venv myenv")
    print("source myenv/bin/activate  # Unix")
    print("myenv\\Scripts\\activate     # Windows")
else:
    print("SUCCESS: You're in a virtual environment!")
    print(f"Environment: {os.path.basename(sys.prefix)}")
    print(f"Package path: {site.getsitepackages()[0]}")
```

### Code Example - Package Usage:
```python
try:
    import pandas as pd
    import requests
    import matplotlib.pyplot as plt
    import numpy as np

    print("All packages loaded successfully!")
    
    # Example usage
    url = "https://jsonplaceholder.typicode.com/todos"
    response = requests.get(url)
    data = pd.DataFrame(response.json())
    
    # Simple analysis
    summary = data.groupby("userId")["id"].count()
    
    # Visualization
    plt.bar(summary.index, summary.values)
    plt.title("Data Analysis Example")
    plt.savefig("analysis.png")
    
except ModuleNotFoundError as e:
    print(f"Missing package: {e}")
    print("Install with: pip install pandas requests matplotlib numpy")
```

### Environment Setup Flow:
```mermaid
flowchart TD
    A[Start Project] --> B{Check Environment}
    B -->|Global| C[Create Virtual Environment]
    B -->|Virtual| D[Activate Environment]
    C --> D
    D --> E[Install Dependencies]
    E --> F[Verify Installation]
    F --> G[Run Code]
    G --> H[Deactivate when done]
```

---

## Modules 09-10: Future Extensions

These modules are currently under development and will cover advanced topics such as:
- **Module 09**: Advanced algorithms and data structures
- **Module 10**: Web development and APIs

---

## How to Use This Repository

1. **Sequential Learning**: Start with Module 00 and progress through each module
2. **Run Examples**: Execute the Python files to see concepts in action
3. **Experiment**: Modify the code to understand how changes affect behavior
4. **Build Projects**: Use concepts from multiple modules to create your own programs

## Prerequisites

- Python 3.7+
- Basic understanding of programming concepts (helpful but not required)

## Installation

1. Clone this repository
2. Navigate to the desired module directory
3. Run Python files: `python ft_filename.py`

## Contributing

This is an educational repository. Feel free to suggest improvements or additional examples!

---

*Happy coding! May your Python journey be filled with enlightenment and bug-free code.* 🐍</content>
<parameter name="filePath">/home/nel-adao/Python_modules/README.md