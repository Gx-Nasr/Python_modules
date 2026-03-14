import functools
import operator
from typing import Callable


def spell_reducer(spells: list[int], operation: str) -> int:
    operations = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }

    if operation not in operations:
        raise ValueError("Invalid operation")

    return functools.reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire_enchant = functools.partial(base_enchantment, 50, "Fire")
    ice_enchant = functools.partial(base_enchantment, 50, "Ice")
    lightning_enchant = functools.partial(base_enchantment, 50, "Earth")

    return {
        "fire_enchant": fire_enchant,
        "ice_enchant": ice_enchant,
        "lightning_enchant": lightning_enchant,
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    @functools.singledispatch
    def cast(spell):
        return "Unknown spell type"

    @cast.register
    def _(spell: int):
        return f"Damage spell with power {spell}"

    @cast.register
    def _(spell: str):
        return f"Enchantment spell: {spell}"

    @cast.register
    def _(spell: list):
        return [cast(s) for s in spell]

    return cast


if __name__ == "__main__":
    def base_enchantment(power: int, element: str, target: str):
        return f"{element} enchantment with {power} power on {target}"

    print("\nTesting spell reducer...")
    list_sp = [40, 30, 20, 10]
    spell_sum = spell_reducer(list_sp, "add")
    print(f"Sum: {spell_sum}")
    spell_sum = spell_reducer(list_sp, "multiply")
    print(f"Product: {spell_sum}")
    spell_sum = spell_reducer(list_sp, "max")
    print(f"Max: {spell_sum}")
    print()

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    # test others
    # print()
    # print("test functools.partial\n")

    # partial_enc = partial_enchanter(base_enchantment)

    # fire_enchant = partial_enc["fire_enchant"]
    # print(fire_enchant("weapon"))
    # ice_enchant = partial_enc["ice_enchant"]
    # print(ice_enchant("focus"))
    # lightning_enchant = partial_enc["lightning_enchant"]
    # print(lightning_enchant("weapon"))
    # print()

    # print("test dingle dispatch\n")

    # spell_dis = spell_dispatcher()
    # print("test with int:")
    # print(spell_dis(5))
    # print("test with str:")
    # print(spell_dis("ice"))
    # print("test with list:")
    # print(spell_dis([1,2]))
    # print("test with unknown:")
    # print(spell_dis({"1", "2"}))
