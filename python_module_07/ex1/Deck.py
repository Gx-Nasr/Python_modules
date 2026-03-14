from ex0.Card import Card
import random
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex0.CreatureCard import CreatureCard


class Deck:
    def __init__(self):
        self.cards: list[Card] = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:

        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True

        return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        card = self.cards.pop(0)
        return card

    def get_deck_stats(self) -> dict:
        deck_stats = {
            'total_cards': 0,
            'creatures': 0,
            'spells': 0,
            'artifacts': 0,
            'avg_cost': 0
        }
        avg_cost = 0

        for card in self.cards:
            deck_stats['total_cards'] += 1
            if isinstance(card, SpellCard):
                deck_stats['spells'] += 1
                avg_cost += card.cost
            elif isinstance(card, ArtifactCard):
                deck_stats['artifacts'] += 1
                avg_cost += card.cost
            elif isinstance(card, CreatureCard):
                deck_stats['creatures'] += 1
                avg_cost += card.cost

        deck_stats['avg_cost'] += round(avg_cost/deck_stats['total_cards'], 2)

        return deck_stats
