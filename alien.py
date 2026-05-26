import pygame

from pygame.sprite import Sprite

class Alien(Sprite):
    """Class Alien to hold all of the atributes and information for the Alien objects. It creates one Alien object."""

    def __init__(self, ai_game):
        """Init method for the class Alien."""

        # Load everything from the parent class (Sprite) before loading this Alien class
        super().__init__()

        # Load and store the image and get the rectangle of the image
        self.image = pygame.image.load('C:/Users/Craig/Desktop/python_work/Alien_Invasion/images/alien.bmp')
        self.rect = self.image.get_rect()

        # Get the screen from Alien Invasion to add the Alien sprite to it
        self.screen = ai_game.screen

        # Get the settings from the Alien Invasion class 
        self.settings = ai_game.settings

        # Start each new Alien near the top left corner of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the Alien's exact horizontal position as we are concerned with the Alien's horizontal speed so we need to know it's exact position
        self.x = float(self.rect.x)

    def update(self):
        """Method to update the aliens to move to the right."""

        self.x = self.x + self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
    

        #print(f"Alien class: self.rect.x: {self.rect.x}") # Debugging code will comment out when working
        #print(f"self.rect.right (IN UPDATE): {self.rect.right}") # Debugging code will comment out when working

    def check_edges(self):
        """Method to check if the fleet has hit the edge of the screen."""
        
        # Get the rect of the screen
        self.screen_rect = self.screen.get_rect()

        #print(f"Alien class: self.screen_rect: {self.screen_rect}") # Debugging code will comment out when working
        #print(f"self.rect.right (IN CHECK_EDGES: {self.rect.right}") # Debugging code will comment out when working
        #print(f"Alien class: self.screen_rect: {self.screen_rect}") # Debugging code will comment out when working
        

        return (self.rect.right >= self.screen_rect.right) or (self.rect.left <= 0)




