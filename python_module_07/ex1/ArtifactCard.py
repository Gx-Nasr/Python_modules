from typing import Dict
from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(
            self, name: str, cost: int,
            rarity: str, durability: int,
            effect: str
    ) -> None:

        super().__init__(name, cost, rarity)

        if durability < 0:
            raise ValueError("Durability can't be negative")

        self.durability = durability
        self.effect = effect

    def play(self, game_state: Dict) -> Dict:
        play_res = {
            'card_played': game_state['name'],
            'mana_used': game_state['cost'],
            'effect': 'Permanent: +1 mana per turn'
            }

        return play_res

    def activate_ability(self) -> Dict:
        ...
