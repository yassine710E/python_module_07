from .EliteCard import EliteCard


def main() -> None:
    obj = EliteCard("Arcane Warrior", 3, "rare")
    obj2 = EliteCard("Enemy", 2, "available")
    obj3 = EliteCard("white Dragon", 5, "super")
    print("EliteCard capabilities:")
    for key, value in obj.get_parent_methods().items():
        print(f"- {key}: {value}")
    print()
    print("Playing Arcane Warrior (Elite Card):")
    print()
    print("Combat phase:")
    print(f"Attack result: {obj.attack(obj2)}")
    obj._cost = 5
    print(f"Defense result: {obj.defend(obj3._cost)}")
    print()
    print("Magic phase:")
    print(
        f"Spell cast: {obj.cast_spell('Fireball', [EliteCard('Enemy1', 2, 'available'), EliteCard('Enemy2', 2, 'available')])}"
    )
    print(f"Mana channel: {obj.channel_mana(7)}")
    print()
    print("Multiple interface implementation successful!")


if __name__ == "__main__":
    print("\n=== DataDeck Ability System ===\n")
    main()
