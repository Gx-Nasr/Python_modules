from typing import Dict, List
from ex0.Card import Card


class SpellCard(Card):
    def __init__(
            self, name: str, cost: int, rarity: str, effect_type: str
    ) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def get_card_info(self):
        return super().get_card_info()

    def play(self, game_state: Dict) -> Dict:
        play_res = {
            'card_played': game_state['name'],
            'mana_used': game_state['cost'],
            'effect': f'Deal 3 {self.effect_type} to target'
        }

        return play_res

    def resolve_effect(self, targets: List) -> Dict:
        ...
