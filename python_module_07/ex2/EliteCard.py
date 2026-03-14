from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    def __init__(
            self,
            name: str,
            cost: int,
            rarity: str,
            attack: int,
            health: int,
            mana: int
    ) -> None:
        super().__init__(name, cost, rarity)
        if attack < 0:
            raise ValueError("Attack can't be negative")
        if health < 0:
            raise ValueError("health can't be negative")
        if mana < 0:
            raise ValueError("Mana pool can't be negative")

        self.attack_d = attack
        self.health = health
        self.mana = mana

    def play(self, game_state: dict, effect: str) -> dict:
        self.mana -= self.cost
        play_dict = {
                'card_played': game_state['name'],
                'mana_used': game_state['cost'],
                'effect': effect
                }

        return play_dict

    def is_playable(self, available_mana: int) -> bool:
        if available_mana >= self.cost:
            return True
        return False

    def attack(self, target, combat_type) -> dict:
        self.mana -= self.cost

        attack_result = {
            'attacker': self.name,
            'target': target,
            'damage': self.attack_d,
            'combat_type': combat_type
        }

        return attack_result

    def defend(self, damage: int) -> dict:
        damage_taken = int(damage/2)
        damage_blocked = damage - damage_taken
        self.health -= damage_taken

        still_alive = False
        if self.health > 0:
            still_alive = True

        defend_res = {
            'defender': self.name,
            'damage_taken': damage_taken,
            'damage_blocked': damage_blocked,
            'still_alive': still_alive
        }

        return defend_res

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        mana_used = len(targets)*self.cost
        spell_res = {}
        if self.mana - mana_used > 0:
            self.mana -= mana_used
            spell_res = {
                'caster': self.name,
                'spell': spell_name,
                'targets': targets,
                'mana_used': mana_used
            }

        return spell_res

    def channel_mana(self, channeled: int) -> dict:
        if channeled < 0:
            raise ValueError("channel can't be Negative")
        self.mana += channeled
        channel_res = {
            'channeled': channeled,
            'total_mana': self.mana
        }

        return channel_res

    def get_card_info(self) -> dict:
        return super().get_card_info()

    def get_combat_stats(self) -> dict:
        combat_info = {
            'heath': self.health,
            'attack': self.attack_d,
            }

        return combat_info

    def get_magic_stats(self) -> dict:
        magic_info = {
            'mana': self.mana,
            'cost': self.cost
        }

        return magic_info
