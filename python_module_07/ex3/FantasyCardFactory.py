from typing import Dict
from ex3.CardFactory import CardFactory
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex0.Card import Rarity


class FantasyCardFactory(CardFactory):

    def __init__(self) -> None:
        self.name = "FantasyCardFactory"

    def create_creature(self, name_or_power: str) -> CreatureCard:
        if name_or_power.lower() == "dragon":

            return CreatureCard(
                "Fire Dragon", 7, Rarity.LEGENDARY.value, 5, 5
                )

        if name_or_power.lower() == "goblin":

            return CreatureCard(
                "Goblin Warrior", 2, Rarity.COMMON.value, 3, 2
                )

        raise ValueError("Unsupported creature type")

    def create_spell(self, name_or_power: str) -> SpellCard:
        if name_or_power.lower() == "fireball":

            return SpellCard(
                "Lightning Bolt", 3, Rarity.RARE.value, "damage"
                             )

        raise ValueError("Unsupported spell type")

    def create_artifact(self, name_or_power: str) -> ArtifactCard:
        if name_or_power.lower() == "mana_ring":

            return ArtifactCard(
                "Mana Ring", 3, Rarity.RARE.value, 3, "+1 mana per turn"
                )

        raise ValueError("Unsupported artifact type")

    def create_themed_deck(self, size: int) -> Dict:
        deck = []
        possible = ["dragon", "goblin", "fireball", "mana_ring"]
        i = 0

        while i < size and i < len(possible):
            try:
                deck.append(self.create_creature(possible[i]))
            except ValueError:
                pass
            try:
                deck.append(self.create_spell(possible[i]))
            except ValueError:
                pass
            try:
                deck.append(self.create_artifact(possible[i]))
            except ValueError:
                pass
            i += 1

        return {
            "factory": self.name,
            "deck_size": len(deck),
            "cards": deck
        }

    def get_supported_types(self) -> Dict:
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball"],
            "artifacts": ["mana_ring"]
        }
