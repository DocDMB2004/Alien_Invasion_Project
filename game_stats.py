class GameStats:
    """Class used to track the statistics from the Alien Invasion game."""

    def __init__(self, ai_game):
        """Init method for GameStats."""

        self.settings = ai_game.settings
        self.reset_stats()

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        print(f"self.ships_left in GameStats {self.ships_left}")