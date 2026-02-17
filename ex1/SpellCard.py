from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self._name,
            "mana_used": self._cost,
            "effect": self.resolve_effect(game_state["targets"])["effect"],
        }

    def resolve_effect(self, targets: list) -> dict:
        return {
            "effect": f"Deal {len(targets)} {self.effect_type} to target",
        }
