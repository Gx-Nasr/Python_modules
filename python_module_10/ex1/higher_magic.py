from typing import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(*args):
        result1 = spell1(*args)
        result2 = spell2(*args)
        return (result1, result2)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(*args):
        return base_spell(*args) * multiplier
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(*args):
        if condition(*args):
            return spell(*args)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(*args):
        results = []
        for spell in spells:
            results.append(spell(*args))
        return results
    return sequence


if __name__ == "__main__":
    def fireball(target: str) -> str:
        return f"Fireball hits {target}"

    def heal(target: str) -> str:
        return f"Heals {target}"

    def base_spell(amount: int) -> int:
        return amount

    def condition(amount: int) -> bool:
        return amount >= 10

    print("\nTesting spell combiner...")
    combine = spell_combiner(fireball, heal)
    print(f'Combined spell result: {combine("Dragon")[0]},'
          f' {combine("Dragon")[1]}')

    amount = 10
    multipling = power_amplifier(base_spell, 3)
    print("\nTesting power amplifier...")
    print(f"Original: {base_spell(amount)}, Amplified: {multipling(amount)}")

    # test others
    # print()
    # conditional = conditional_caster(condition, base_spell)
    # print(f"test with > 10: {conditional(15)}")
    # print(f"test with < 10: {conditional(5)}")
    # print()

    # sequence = spell_sequence([fireball, heal])
    # print(f'test sequence: {sequence("Dragon")}')
