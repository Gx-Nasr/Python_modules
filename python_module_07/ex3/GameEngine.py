from typing import Dict
from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:

    def __init__(self) -> None:
        self.factory = None
        self.strategy = None
        self.hand = []
        self.turns = 0
        self.total_damage = 0

    def configure_engine(
            self, factory: CardFactory, strategy: GameStrategy
                         ) -> None:
        self.factory = factory
        self.strategy = strategy
        deck = factory.create_themed_deck(3)
        self.hand = deck["cards"]

        self.turns = 0
        self.total_damage = 0

    def simulate_turn(self, target_player: list) -> Dict:
        if self.factory is None or self.strategy is None:
            raise ValueError("Engine not configured")

        self.turns += 1

        result = self.strategy.execute_turn(self.hand, target_player)

        self.total_damage += result['damage_dealt']

        return result

    def get_engine_status(self) -> Dict:
        return {
            "turns_simulated": self.turns,
            "strategy_used": self.strategy.get_strategy_name(),
            "total_damage": self.total_damage,
            "cards_in_hand": len(self.hand)
        }
