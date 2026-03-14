from typing import List, Dict
from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):

    def __init__(self) -> None:
        self._name = "AggressiveStrategy"

    def execute_turn(self, hand: List, battlefield: List) -> Dict:
        cards_played = []
        mana_used = 0
        damage_dealt = 0

        max_mana = 5

        for card in hand:
            if mana_used + card.cost <= max_mana:
                cards_played.append(card.name)
                mana_used += card.cost

                if hasattr(card, "attack"):
                    damage_dealt += card.attack

                if hasattr(card, "effect_type"):
                    if card.effect_type == "damage":
                        damage_dealt += 5

        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": battlefield,
            "damage_dealt": damage_dealt,
        }

    def get_strategy_name(self) -> str:
        return self._name

    def prioritize_targets(self, available_targets: List) -> List:
        if "Enemy Player" in available_targets:
            return ["Enemy Player"]
        return []
