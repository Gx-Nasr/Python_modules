from typing import Dict
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack: int,
        health: int,
        rating: int
    ) -> None:
        super().__init__(name, cost, rarity)

        if attack < 0:
            raise ValueError("Attack can't be Negative")
        if health < 0:
            raise ValueError("Health can't be Negative")
        if rating < 0:
            raise ValueError("Rating can't be Negative")

        self.attack = attack
        self.health = health
        self.rating = rating

        self.wins = 0
        self.losses = 0

    def play(self, game_state: Dict) -> Dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Tournament card ready for battle"
        }

    def attack(self, target) -> Dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage": self.attack
        }

    def defend(self, incoming_damage: int) -> Dict:
        self.health -= incoming_damage

        return {
            "defender": self.name,
            "remaining_health": self.health
        }

    def get_combat_stats(self) -> Dict:
        return {
            "attack": self.attack,
            "health": self.health
        }

    def calculate_rating(self) -> int:
        return self.rating + (self.wins * 16) - (self.losses * 16)

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses

    def get_rank_info(self) -> Dict:
        return {
            "wins": self.wins,
            "losses": self.losses,
            "rating": self.calculate_rating()
        }

    def get_tournament_stats(self) -> Dict:
        return {
            "name": self.name,
            "record": f"{self.wins}-{self.losses}",
            "rating": self.calculate_rating()
        }
