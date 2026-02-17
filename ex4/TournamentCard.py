from ex0.Card import Card
from ex2.Combatable import Combatable

from .Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name, cost, rarity, id):
        super().__init__(name, cost, rarity)
        self.id = id
        self.wins = 0
        self.losses = 0

    def defend(self, incoming_damage: int) -> dict:
        pass

    def get_rank_info(self) -> dict:
        pass

    def get_combat_stats(self) -> dict:
        pass

    def play(self, game_state: dict) -> dict:
        return {"card_played": self._name, "mana_used": self._cost}

    def attack(self, target) -> dict:
        are_equal = False
        if self._cost > target._cost:
            winner = self.id
            loser = target.id
            self.update_wins(1)
            target.update_losses(1)
        elif self._cost < target._cost:
            winner = target.id
            loser = self.id
            target.update_wins(1)
            self.update_losses(1)

        else:
            are_equal = True

        if not are_equal:
            return {"winner": winner, "loser": loser, "are_equal": are_equal}
        else:
            return {"are_equal": are_equal}

    def calculate_rating(self) -> int:
        return self.wins - self.losses

    def get_tournament_stats(self) -> dict:
        return {
            "interfaces": [
                item.__name__
                for item in self.__class__.mro()
                if item.__name__ not in [self.__class__.__name__, "ABC", "object"]
            ],
            "record": f"{self.wins}-{self.losses}",
        }

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses
