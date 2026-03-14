from .CreatureCard import CreatureCard
from .Card import Rarity


def main() -> None:
    print("\n=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:\n")
    print("CreatureCard Info:")
    try:
        card = CreatureCard(
            'Fire Dragon', 5, Rarity.LEGENDARY.value, 7, 5, 'Creature'
            )
    except ValueError as e:
        print(e)
        return

    card_info = card.get_card_info()
    print(f"{card_info}\n")

    mana_points = 6
    print(f"Playing Fire Dragon with {mana_points} mana available:")
    print(f"Playable: {card.is_playable(mana_points)}")

    if card.is_playable(mana_points):
        print(f"Play result: {card.play(card_info)}\n")

        print("Fire Dragon attacks Goblin Warrior:")
        print(f"Attack result: {card.attack_target('Goblin Warrior')}\n")

    else:
        print("can't play the, you don't have mana\n")

    insufficient_mana = 3
    print(f"Testing insufficient mana ({insufficient_mana} available):")
    print(f"Playable: {card.is_playable(insufficient_mana)}")

    print("\nAbstract pattern successfully demonstrated!")


main()
