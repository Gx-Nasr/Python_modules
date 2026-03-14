from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform
from ex0.Card import Rarity


def main() -> None:

    print("\n=== DataDeck Tournament Platform ===\n")

    print("Registering Tournament Cards...\n")

    platform = TournamentPlatform()

    try:
        dragon = TournamentCard(
            "Fire Dragon", 5, Rarity.LEGENDARY.value, 7, 5, 1200
            )

        wizard = TournamentCard(
            "Ice Wizard", 4, Rarity.EPIC.value, 5, 4, 1150
            )

    except ValueError as e:
        print(e)
        return

    dragon_id = platform.register_card(dragon)
    wizard_id = platform.register_card(wizard)

    print(f"Fire Dragon (ID: {dragon_id}):")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print(f"- Rating: {dragon.calculate_rating()}")
    print(f"- Record: {dragon.wins}-{dragon.losses}\n")

    print(f"Ice Wizard (ID: {wizard_id}):")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print(f"- Rating: {wizard.calculate_rating()}")
    print(f"- Record: {wizard.wins}-{wizard.losses}\n")

    print("Creating tournament match...")
    result = platform.create_match(dragon_id, wizard_id)
    print(f"Match result: {result}\n")

    print("Tournament Leaderboard:")

    leaderboard = platform.get_leaderboard()

    position = 1
    for item in leaderboard:
        print(f"{position}. {item}")
        position += 1

    print("\nPlatform Report:")

    report = platform.generate_tournament_report()
    print(report)

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


main()
