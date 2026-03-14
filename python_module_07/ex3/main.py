from ex3.GameEngine import GameEngine
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy


def main() -> None:
    print("\n=== DataDeck Game Engine ===\n")

    print("Configuring Fantasy Card Game...")

    fantasy_factory = FantasyCardFactory()
    aggressive_strategy = AggressiveStrategy()
    game = GameEngine()
    game.configure_engine(fantasy_factory, aggressive_strategy)
    print(f"Factory: {fantasy_factory.name}")
    print(f"Strategy: {aggressive_strategy.get_strategy_name()}")

    print(f"Available types: {fantasy_factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")

    for_comma = len(game.hand)
    print("Hand: [", end="")
    for card in game.hand:
        print(f"{card.name} ({card.cost})", end="")
        if for_comma > 1:
            print(", ", end="")
        for_comma -= 1
    print("]")

    targets = ["Goblin Warrior", "Enemy Player"]
    enemy = aggressive_strategy.prioritize_targets(targets)

    try:
        turn_result = game.simulate_turn(enemy)
    except ValueError as e:
        print(e)
        return

    print("\nTurn execution:")
    print(f"Strategy: {aggressive_strategy.get_strategy_name()}")
    print(f"Actions: {turn_result}")

    print("\nGame Report:")

    print(game.get_engine_status())

    print()
    print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")


main()
