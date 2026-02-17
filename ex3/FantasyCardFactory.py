from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard

from .CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    def create_creature(self, name_or_power: dict) -> Card:
        obj = CreatureCard(
            name_or_power["name"],
            name_or_power["cost"],
            name_or_power["rarity"],
            name_or_power["attack"],
            name_or_power["health"],
        )
        self.cards_creature.append(obj)
        return obj

    def create_spell(self, name_or_power: dict) -> Card:
        obj = SpellCard(
            name_or_power["name"],
            name_or_power["cost"],
            name_or_power["rarity"],
            name_or_power["effect"],
        )
        self.cards_spell.append(obj)
        return obj

    def create_artifact(self, name_or_power: dict) -> Card:
        obj = ArtifactCard(
            name_or_power["name"],
            name_or_power["cost"],
            name_or_power["rarity"],
            name_or_power["durability"],
            name_or_power['effect']
        )
        self.cards_artifact.append(obj)
        return obj

    def create_themed_deck(self, size: int) -> dict:
        return {
            "creatures": [card._name for card in self.cards_creature],
            "spells": [card._name for card in self.cards_spell],
            "artifacts": [card._name for card in self.cards_artifact],
        }

    def get_supported_types(self) -> dict:
        pass
