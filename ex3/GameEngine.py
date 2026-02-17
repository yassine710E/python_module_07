from ex0.CreatureCard import CreatureCard

from .CardFactory import CardFactory
from .GameStrategy import GameStrategy


class GameEngine:
    simulated = 0
    def configure_engine(self, factory: CardFactory, strategy: GameStrategy) -> None:
        print("Configuring Fantasy Card Game...")
        self.factory = factory
        self.strategy = strategy
        GameEngine.simulated += 1
        print(f"Factory: {factory.__class__.__name__}")
        print(f"strategy: {strategy.__class__.__name__}")
        print(f"Available types: {factory.create_themed_deck(0)}")

    def simulate_turn(self) -> dict:
        s = sum([v._cost for v in self.strategy.data["battlefield"]])
        return {
            "hand": {
                value._name: sum(
                    [1 for v in self.strategy.data["hand"] if v._name == value._name]
                )
                for value in self.strategy.data["hand"]
            },
            "strategy": self.strategy.get_strategy_name(),
            "actions": {
                "cards_played": [v._name for v in self.strategy.data["battlefield"]],
                "mana_used": s,
                "targets_attacked": [
                    v.attack_data["target"]
                    for v in self.strategy.data["battlefield"]
                    if isinstance(v, CreatureCard)
                ],
                "damage_dealt": sum(
                    [
                        v.attack_data["damage_dealt"]
                        for v in self.strategy.data["battlefield"]
                        if isinstance(v, CreatureCard)
                    ]
                ),
            },
        }

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": GameEngine.simulated,
            "strategy_used": self.simulate_turn()["strategy"],
            "total_damage": self.simulate_turn()["actions"]["damage_dealt"],
            "cards_created": len(self.simulate_turn()["hand"]),
        }
