class Settings:
    """A class to store all of the settings for the Alien Invasion game."""

    def __init__(self):
        """Initialize the games settings."""
        # Screen Settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230) # This makes is a tuple which is immutable (cannot be changed)

        # Settings for the ship
        self.ship_speed = 2.5
        self.ship_limit = 3

        # Settings for the bullet(s)
        self.bullet_speed = 5.5
        self.bullet_width = 10
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Alien Speed settings
        self.alien_speed = 1.0
        self.alien_fleet_drop_speed = 40

        # Fleet direction of 1 represent right and -1 represents left
        self.fleet_direction = 1



