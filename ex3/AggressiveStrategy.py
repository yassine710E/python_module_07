from .GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        dict_data = {"hand": hand, "battlefield": battlefield}
        self.data = dict_data
        return dict_data

    def get_strategy_name(self) -> str:
        return self.__class__.__name__

    def prioritize_targets(self, available_targets: list) -> list:
        return [{"name": obj._name, "cost": obj._cost} for obj in available_targets]
