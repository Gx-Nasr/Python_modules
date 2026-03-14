from ex2.EliteCard import EliteCard
from ex0.Card import Rarity


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")

    print("EliteCard capabilities:")
    print("- Card: ['play', 'get_card_info', 'is_playable']")
    print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']")
    print()

    try:
        arcan = EliteCard(
            "Arcane Warrior", 2, Rarity.EPIC.value, 5, 9, 10
            )

    except ValueError as e:
        print(e)
        return

    print(f"Playing {arcan.name} (Elite Card):\n")

    print("Combat phase:")
    attack_result = arcan.attack("Enemy", "melee")
    print(f"Attack result: {attack_result}")

    defense = arcan.defend(5)
    print(f"Defense result: {defense}")
    print()

    print("Magic phase:")
    spell = arcan.cast_spell('Fireball',  ['Enemy1', 'Enemy2'])

    print(f"Spell cast: {spell}")
    magic_channel = arcan.channel_mana(3)
    print(f"Mana channel: {magic_channel}")
    print()

    print("Multiple interface implementation successful!")


main()
