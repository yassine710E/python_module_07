import random

from ex0.Card import Card

from .Combatable import Combatable
from .Magical import Magical


class EliteCard(Card, Combatable, Magical):
    combat_type = ["melee", "ranged", "unarmed", "magical"]

    def play(self, game_state: dict) -> dict:
        pass

    def attack(self, target) -> dict:
        return {
            "attacker": self._name,
            "target": target._name,
            "damage": self._cost + target._cost,
            "combat_type": random.choice(EliteCard.combat_type),
        }

    def defend(self, incoming_damage: int) -> dict:
        if incoming_damage > self._cost:
            d_taken = incoming_damage
            d_blocked = 0
        elif incoming_damage == self._cost:
            d_taken = self._cost // 2
            d_blocked = self._cost - (d_taken)
        else:
            d_taken = 0
            d_blocked = incoming_damage

        return {
            "defender": self._name,
            "damage_taken": d_taken,
            "damage_blocked": d_blocked,
            "still_alive": False if d_taken and not d_blocked else True,
        }

    def get_combat_stats(self) -> dict:
        pass

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        self._wasted_mana = sum([obj._cost for obj in targets])
        return {
            "caster": self._name,
            "spell": spell_name,
            "targets": [obj._name for obj in targets],
            "mana_used": self._wasted_mana,
        }

    def channel_mana(self, amount: int) -> dict:
        return {"channeled": amount - self._wasted_mana, "total_mana": amount}

    def get_magic_stats(self) -> dict:
        pass

    def get_parent_methods(self) -> dict:
        i = 1
        r_value = {}
        while self.__class__.mro()[i].__name__ != "ABC":
            r_value[self.__class__.mro()[i].__name__] = [
                name
                for name in dir(self.__class__.mro()[i])
                if "__" not in name and name != "_abc_impl"
            ]
            i += 1
        return r_value
