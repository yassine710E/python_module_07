from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(
        self, name: str, cost: int, rarity: str, durability: int, effect: str
    ) -> None:
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        return {
            "name": self._name,
            "mana_used": self._cost,
            "effect": self.effect,
        }

    def activate_ability(self) -> dict:
        if self.durability <= 0:
            return {"status": "not-activated"}
        else:
            self.durability -= 1
            return {"name": self._name, "effect": self.effect, "status": "activated"}
