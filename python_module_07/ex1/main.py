from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex0.CreatureCard import CreatureCard
from ex1.Deck import Deck
from ex0.Card import Rarity


def main() -> None:
    print("\n=== DataDeck Deck Builder ===\n")

    print("Building deck with different card types...")

    deck = Deck()

    try:
        spell = SpellCard('Lightning Bolt', 3, Rarity.COMMON.value, 'damage')

        artifact = ArtifactCard(
            'Mana Crystal', 2, Rarity.RARE.value, 5, '+1 mana per turn'
            )

        creature = CreatureCard(
            'Fire Dragon', 5, Rarity.LEGENDARY.value, 7, 5,
            'Creature summoned to battlefield')

    except ValueError as e:
        print(e)
        return

    card_list = [spell, artifact, creature]

    for card in card_list:
        deck.add_card(card)

    print(f"Deck stats: {deck.get_deck_stats()}")

    print("\nDrawing and playing cards:")
    type = "unknown"

    len_c = len(deck.cards)

    for i in range(len_c):
        card = deck.draw_card()

        if isinstance(card, SpellCard):
            type = "Spell"
        elif isinstance(card, ArtifactCard):
            type = "Artifact"
        elif isinstance(card, CreatureCard):
            type = "Creature"

        print(f"Drew: {card.name} ({type})")
        print(f"Play result: {card.play(card.get_card_info())}")
        print()

    print("Polymorphism in action: Same interface, different card behaviors!")


main()
