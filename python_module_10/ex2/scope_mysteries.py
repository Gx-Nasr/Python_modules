from typing import Callable


def mage_counter() -> Callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power

    def accumulator(amount: int):
        nonlocal total_power
        total_power += amount
        return total_power

    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    storage = {}

    def store(key: str, value: str):
        storage[key] = value

    def recall(key: str):
        try:
            return storage[key]
        except KeyError:
            return "Memory not found"

    return {
        "store": store,
        "recall": recall
    }


if __name__ == "__main__":
    print("\nTesting mage counter...")
    counter = mage_counter()
    i = 1
    while i <= 3:
        print(f"Call {i}: {counter()}")
        i += 1
    print()

    print("Testing enchantment factory...")
    enchant1 = enchantment_factory("Flaming")
    print(enchant1("Sword"))

    enchant2 = enchantment_factory("Frozen")
    print(enchant2("Shield"))

    # test others
    # print()
    # initial_power = 15
    # spell = spell_accumulator(initial_power)
    # print(f"old: {initial_power}, new: {spell(15)}")

    # print()
    # memory_dict = memory_vault()
    # store = memory_dict["store"]
    # recall = memory_dict["recall"]

    # print("add key: 1, value: nasser")
    # store("1", "nasser")
    # print(f'1: {recall("1")}')
    # print("Test with undefine key: 2")
    # print(f'2: {recall("2")}')
