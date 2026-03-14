from ex0.Card import Card


class CreatureCard(Card):
    def __init__(
            self, name: str, cost: int,
            rarity: str, attack: int,
            health: int, c_type: str = None
                 ) -> None:
        super().__init__(name, cost, rarity)

        if attack < 0:
            raise ValueError("Attack can't be negative")
        if health < 0:
            raise ValueError("Health can't be negative")

        self.c_type = c_type
        self.attack = attack
        self.health = health

    def play(self, game_state: dict) -> dict:
        play_dict = {
                'card_played': game_state['name'],
                'mana_used': game_state['cost'],
                'effect': 'Creature summoned to battlefield'
                }

        return play_dict

    def get_card_info(self) -> dict:
        card_info = super().get_card_info()
        card_info['type'] = self.c_type
        card_info['attack'] = self.attack
        card_info['health'] = self.health

        return card_info

    def is_playable(self, available_mana: int) -> bool:
        if available_mana > self.cost:
            return True
        return False

    def attack_target(self, target) -> dict:
        attack_dict = {'attacker': self.name,
                       'target': target,
                       'damage_dealt': self.attack,
                       'combat_resolved': True
                       }

        return attack_dict
