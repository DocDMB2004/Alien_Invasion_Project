import pygame

class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Main method of the Ship class to initialize the variables and set its starting position"""

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Create an instance of the settings class
        self.settings = ai_game.settings

        # Load the ship image and get its rect
        self.image = pygame.image.load('C:/Users/Craig/Desktop/python_work/Alien_Invasion/images/ship.bmp')
        self.rect = self.image.get_rect()

        # Start each new ship at the bottom image of the screen
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ship's exact horizontal position
        self.x = float(self.rect.x)
        #print(f"self.x: {self.x}") # Debugging code
        #print(f"self.rect.right.x: {self.rect.right}") # Debugging code
        #print(f"self.rect.left.x:  {self.rect.left}") # Debugging code
        #print(f"self.rect.midbottom.x: {self.rect.midbottom}") # Debugging code

        # Store a float for the ship's exact vertical position
        self.y = float(self.rect.y)
        #print(f"self.y: {self.y}") # Debugging code
        #print(f"self.rect.top.y: {self.rect.top}") # Debugging code
        #print(f"self.rect.bottom.y:  {self.rect.bottom}") # Debugging code
        #print(f"self.rect.midtop.y: {self.rect.midtop}\n") # Debugging code

        # Ship motions variables to move the ship when a key is pressed and helpd o
        self.moving_right = False
        self.moving_left = False
    
    def update_movement(self):
        """Method to update the movement of the ship when a key is pressed down and held."""

        # Update the ship's x-value not the rect

        # if self.moving_right == True (move the ship right while the key is pressed down - 1 pixel at a time)
        if (self.moving_right and (self.rect.right < self.screen_rect.right)):
            #self.rect.x += 1
            self.x = self.x + self.settings.ship_speed
        
        # if self.moving_left == True (move the ship left while the key is pressed down - 1 pixel at a time)
        if (self.moving_left and (self.rect.left > self.screen_rect.left)):
            #self.rect.x -= 1
            self.x = self.x - self.settings.ship_speed

        # Update the rect object from self.x
        self.rect.x = self.x

    def center_ship(self):
        """Method to center the ship after being hit by an alien."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
    
    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

