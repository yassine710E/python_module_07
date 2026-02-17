from ex0.CreatureCard import CreatureCard

from .ArtifactCard import ArtifactCard
from .Deck import Deck
from .SpellCard import SpellCard


def main() -> None:
    print()
    print("=== DataDeck Deck Builder ===")
    print()
    print("Building deck with different card types...")
    player_info = {"name": "p1", "mana": 12}
    obj_deck = Deck()
    obj_deck.add_card(CreatureCard("Fire Dragon", 5, "Legendary", 7, 5))
    obj_deck.add_card(
        ArtifactCard("Ancient Shield", 3, "common", 10, "Permanent: +1 mana per turn")
    )
    obj_deck.add_card(
        SpellCard("Fireball", 4, "common", "damage"),
    )
    print(f"Deck stats: {obj_deck.get_deck_stats()}")
    print()
    print("Drawing and playing cards: ")
    print()
    for i in range(3):
        obj_card = obj_deck.draw_card()
        print(
            f"Drew: {obj_card._name} ({obj_card.__class__.__name__.replace('Card', '')})"
        )
        if isinstance(obj_card, CreatureCard):
            game_state = {
                "mana": player_info["mana"],
                "effect": "Creature summoned to battlefield",
            }
        elif isinstance(obj_card, SpellCard):
            game_state = {"targets": ["Shadow Curse", "Frost Nova", "Arcane Blast"]}
        else:
            game_state = {}
        print(f"play result: {obj_card.play(game_state)}")
        print()
    print("Polymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
