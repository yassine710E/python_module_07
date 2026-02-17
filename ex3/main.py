from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard

from .AggressiveStrategy import AggressiveStrategy
from .FantasyCardFactory import FantasyCardFactory
from .GameEngine import GameEngine


def main() -> None:
    # create FantasyCardFactory instance
    obj_fantasy = FantasyCardFactory()
    obj_fantasy.create_creature(
        {"name": "dragon", "cost": 4, "rarity": "rare", "attack": 5, "health": 10}
    )
    obj_fantasy.create_creature(
        {"name": "goblin", "cost": 2, "rarity": "available", "attack": 5, "health": 10}
    )
    obj_fantasy.create_spell(
        {
            "name": "fireball",
            "cost": 6,
            "rarity": "rare",
            "effect": "distruct all enemies",
        }
    )
    obj_fantasy.create_artifact(
        {
            "name": "mana_ring",
            "cost": 6,
            "rarity": "rare",
            "durability": 6,
            "effect": "distruct all enemies",
        }
    )
    # create  AggressiveStrategy instance
    obj_strategy = AggressiveStrategy()
    creature1 = CreatureCard("Goblin Warrior", 5, "rare", 5, 10)
    creature1.attack_target(CreatureCard("Enemy Player", 3, "not rare", 3, 6))
    creature2 = CreatureCard("Fire Dragon", 3, "rare", 4, 10)
    spell = SpellCard("Lightning Bolt", 2, "rare", "distruct all enemies")
    obj_strategy.execute_turn(
        [
            creature2,
            creature1,
            spell,
            creature2,
            creature1,
            spell,
            creature2,
            spell,
            creature2,
            creature2,
        ],
        [
            creature1,
            spell,
        ],
    )
    # create GameEngine instance
    obj_game_engine = GameEngine()
    obj_game_engine.configure_engine(obj_fantasy, obj_strategy)
    print()
    print("Simulating aggressive turn...")
    i = 0
    print("Hand: [", end="")
    for key, value in obj_game_engine.simulate_turn()["hand"].items():
        e = "" if i == len(obj_game_engine.simulate_turn()["hand"]) - 1 else ", "
        print(f"{key} ({value})", end=e)
        i += 1
    print("]")
    print()
    print("Turn execution:")
    print(f"Strategy: {obj_game_engine.simulate_turn()['strategy']}")
    print(f"Actions: {obj_game_engine.simulate_turn()['actions']}")
    print()
    print("Gane Report:")
    print(obj_game_engine.get_engine_status())
    print()
    print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")


if __name__ == "__main__":
    print("\n=== DataDeck Game Engine ===\n")
    main()
