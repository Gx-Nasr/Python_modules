from typing import Dict
from ex4.TournamentCard import TournamentCard


class TournamentPlatform:

    def __init__(self) -> None:
        self.cards = {}
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        card_id = f"{card.name.split()[1].lower()}_00{str(len(self.cards)+1)}"

        self.cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> Dict:
        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]
        winner_rating = 0
        loser_rating = 0

        if card1.attack > card2.attack:
            winner_id = card1_id
            loser_id = card2_id
            card1.update_wins(1)
            card2.update_losses(1)
            winner_rating = card1.calculate_rating()
            loser_rating = card2.calculate_rating()
        else:
            winner_id = card2_id
            loser_id = card1_id
            card2.update_wins(1)
            card1.update_losses(1)
            winner_rating = card2.calculate_rating()
            loser_rating = card1.calculate_rating()

        self.matches_played += 1

        return {
            'winner': winner_id,
            'loser': loser_id,
            'winner_rating': winner_rating,
            'loser_rating': loser_rating
        }

    def get_leaderboard(self) -> list:
        leaderboard = []

        for card in self.cards.values():
            info = card.get_rank_info()
            leaderboard.append(
                f"{card.name} - Rating: {info['rating']}"
                f" ({info['wins']}-{info['losses']})"
            )

        return leaderboard

    def generate_tournament_report(self) -> Dict:
        avg_cards = 0
        counter = 0
        for item in self.cards.values():
            avg_cards += item.rating
            counter += 1
        avg_cards = int(avg_cards / counter)

        return {
            "total_cards": len(self.cards),
            "matches_played": self.matches_played,
            'avg_rating': avg_cards,
            "platform_status": "active"
        }
