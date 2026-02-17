from .TournamentPlatform import TournamentCard, TournamentPlatform


def main() -> None:
    print("\n=== DataDeck Tournament Platform ===\n")
    print("Registering Tournament Cards...\n")
    tournament_card_1 = TournamentCard("Fire Dragon", 10, "rare", "dragon_001")
    tournament_card_2 = TournamentCard("ice Wizard", 5, "rare", "wizard_001")

    tournament_platform = TournamentPlatform()
    print(tournament_platform.register_card(tournament_card_1))
    print()
    print(tournament_platform.register_card(tournament_card_2))
    print()
    print("Creating tournament match...")
    print(
        f"Match result: {tournament_platform.create_match(tournament_card_1.id, tournament_card_2.id)}"
    )
    print()
    print("Tournament Leaderboard:")
    i = 1
    for item in tournament_platform.get_leaderboard():
        print(f"{i}. {item['name']} - Classement: {item['rating']} ({item['record']})")
        i += 1
    print()
    print("Platform Report:")
    print(tournament_platform.generate_tournament_report())


if __name__ == "__main__":
    main()
