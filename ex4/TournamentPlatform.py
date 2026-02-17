from .TournamentCard import TournamentCard


class TournamentPlatform:
    matched_play = 0

    def __init__(self):
        self.cards = []

    def register_card(self, card: TournamentCard) -> str:
        self.cards.append(card)
        return f"{card._name} (ID: {card.id})\n\
- Interfaces: {card.get_tournament_stats()['interfaces']}\n\
- Classement: {self.get_rank_from_leaderboard(card.id)}\n\
- Record: {card.get_tournament_stats()['record']}"

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = self.r_card_by_id(card1_id)
        card2 = self.r_card_by_id(card2_id)
        r_value = card1.attack(card2)
        self.__class__.matched_play += 1
        if r_value["are_equal"]:
            return {
                "player1": card1_id,
                "player2": card2_id,
                "p1_rating": self.get_rank_from_leaderboard(card1_id),
                "p2_rating": self.get_rank_from_leaderboard(card2_id),
            }
        else:
            return {
                "winner": r_value["winner"],
                "loser": r_value["loser"],
                "winner_classement": self.get_rank_from_leaderboard(r_value["winner"]),
                "loser_classement": self.get_rank_from_leaderboard(r_value["loser"]),
            }

    def get_rank_from_leaderboard(self, card_id: str) -> int:
        return [d["rating"] for d in self.get_leaderboard() if d["id"] is card_id][0]

    def r_card_by_id(self, card_id: str) -> TournamentCard:
        for card in self.cards:
            if card.id == card_id:
                return card
        return None

    def get_rating_list(self, card: TournamentCard):
        rates = [
            {"id": card.id, "count_rating": card.calculate_rating()}
            for card in self.cards
        ]
        rates = sorted(rates, key=lambda item: item["count_rating"], reverse=True)
        return rates.index({"id": card.id, "count_rating": card.calculate_rating()}) + 1

    def get_leaderboard(self) -> list:
        return [
            {
                "id": card.id,
                "name": card._name,
                "record": card.get_tournament_stats()["record"],
                "rating": self.get_rating_list(card),
            }
            for card in self.cards
        ]

    def generate_tournament_report(self) -> dict:
        return {
            "total_card": len(self.cards),
            "matches_played": self.__class__.matched_play,
            "avg_cost": sum([card._cost for card in self.cards]) / len(self.cards),
            "platform_status": "active",
        }
