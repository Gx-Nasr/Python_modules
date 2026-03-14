from abc import ABC, abstractmethod
from enum import Enum


class Rarity(Enum):
    COMMON = "Common"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"
    UNIQUE = "Unique"


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str):
        if cost < 0:
            raise ValueError("Cost Can't be negative")

        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        ...

    def get_card_info(self) -> dict:
        card_info = {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity
            }

        return card_info

    def is_playable(self, available_mana: int) -> bool:
        ...
