import random

from ex0.Card import Card


class Deck:
    def __init__(self):
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        old_len = len(self.cards)
        self.cards = [card for card in self.cards if card._name is not card_name]
        new_len = len(self.cards)
        if old_len == new_len:
            return False
        else:
            return True

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        card = random.choice(self.cards)
        self.remove_card(card._name)
        return card

    def get_count(self, card_type: str) -> int:
        counter = sum(
            [
                1
                for card in self.cards
                if card.__class__.__name__.replace("Card", "") in card_type
            ]
        )
        return counter

    def get_deck_stats(self) -> dict:
        c_creatures = self.get_count("Creature")
        c_spells = self.get_count("Spell")
        c_artifacts = self.get_count("Artifact")
        avg_cost = sum([card._cost for card in self.cards]) / len(self.cards)
        return {
            "total_cards": len(self.cards),
            "creatures": c_creatures,
            "spells": c_spells,
            "artifacts": c_artifacts,
            "avg_cost": avg_cost,
        }
