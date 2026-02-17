from .CreatureCard import CreatureCard


def main() -> None:
    obj = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    player_info = {"name": "p1", "mana": 6, "cards": [obj]}
    card_info = {
        "name": obj._name,
        "cost": obj._cost,
        "rarity": obj._rarity,
        "type": "Creature",
        "attack": obj.attack,
        "health": obj.health,
    }
    print()
    print("=== Datadeck Card Foundation ===")
    print()
    print("Testing Abstract Base Class Design:")
    print()
    print("CreatureCard Info :")
    print(card_info)
    print()
    print(f"Playing Fire Dragon with {player_info['mana']} mana available:")
    play_result = (
        obj.play(
            {"mana": player_info["mana"], "effect": "Creature summoned to battlefield"}
        )
        if obj.is_playable(player_info["mana"])
        else None
    )
    print(f"Playable: {obj.is_playable(player_info['mana'])}")
    if play_result:
        player_info["mana"] -= obj._cost
        print(f"Play results: {play_result}")
    print()
    # same declaration of other player but without printing
    obj2 = CreatureCard("Goblin Warrior", 2, "Legendary", 7, 5)
    player_info2 = {"name": "p2", "mana": 5, "cards": [obj2]}
    play_result2 = (
        obj2.play(
            {"mana": player_info2["mana"], "effect": "Creature summoned to battlefield"}
        )
        if obj.is_playable(player_info2["mana"])
        else None
    )
    print(play_result2)
    if play_result2:
        print(f"{obj._name} attacks {obj2._name}: ")
        print(f"Attack result: {obj.attack_target(obj2)}")
        if obj.attack_target(obj2)["combat_resolved"]:
            player_info["mana"] += obj2._cost
            player_info2["mana"] -= obj._cost + obj2._cost
    play_result = (
        obj.play(
            {"mana": player_info["mana"], "effect": "Creature summoned to battlefield"}
        )
        if obj.is_playable(player_info["mana"])
        else None
    )
    if not play_result:
        print()
        print(f"Testing insufficient mana ({player_info['mana']} available):")
        print(f"Playable: {obj.is_playable(player_info['mana'])}")
        print()
    print("Abstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
