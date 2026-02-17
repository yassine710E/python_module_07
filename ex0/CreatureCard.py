from .Card import Card


class CreatureCard(Card):
    def __init__(
        self, name: str, cost: int, rarity: str, attack: int, health: int
    ) -> None:
        super().__init__(name, cost, rarity)
        if (
            not isinstance(attack, int)
            or not isinstance(health, int)
            or health < 0
            or attack < 0
        ):
            raise ValueError("attack and health are not valid")
        self.attack = attack
        self.health = health

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self._name,
            "mana_used": self._cost,
            "effect": game_state["effect"],
        }

    def attack_target(self, target) -> dict:
        if target._cost >= self._cost:
            d_dealt = 0
            combat_result = False
        else:
            d_dealt = target._cost + self._cost
            combat_result = True
        r_value = {
            "attacker": self._name,
            "target": target._name,
            "damage_dealt": d_dealt,
            "combat_resolved": combat_result,
        }
        self.attack_data = r_value
        return r_value
