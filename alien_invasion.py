import sys
import pygame
import pygame.font

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from time import sleep
from button import Button

class AlienInvasion:
    # Create an AlienInvasion class to manage game assets and behaviour

    def __init__(self):
        """Initialize the game and create game resources."""
        pygame.init()

        # Setup the clock so that the frame rate is the same across all systems
        self.clock = pygame.time.Clock()

        # Setup the instance of the Settings class for the game
        self.settings = Settings()

        # Setup the surface of the screen and set the display size to 1200 x 800. This is a tuple and is immutable. COnfigure the caption - Title of the frame and set the color as well
        #self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))

        # Set the screen to full screen mode
        #self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        # For debugging reasons make the screen not the FULLSCREEN
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height), pygame.RESIZABLE)
        self.screen_rect = self.screen.get_rect()
        self.screen_rect_x = self.screen_rect.x
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion - Craig Kindel")


        # Create an instance of the class GameStats
        self.stats = GameStats(self)

        # Create an instance of the class ship and pass the class AlienInvasion (self) as the parameter to Ship. This gives Ship all of the access to the resources of AlienInvasion
        self.ship = Ship(self) 

        # Create the Group that holds bullets (Is a list with some extra functionality from pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()

        # Create an instance of the class Alien and pass AlienInvasion to it for the init method in Alien(self, ai_game)
        self.alien = Alien(self)

        # Create the Group that holds all fo the Alien fleet. The Alien fleet is a list with some extra functionality from pygame.sprite.Group
        self.aliens = pygame.sprite.Group()

        # Game Active state
        self.game_active = False

        # Game Over state
        self.game_over_state = False

        # Call the helper method _create_fleet() for the alients for testing
        self._create_fleet()

        # Create an instance of the class Button
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Start the main loop for the game and keep the screen visible. The game is controlled by the run_game method."""

        while True:
            self._check_events() # Check for events

            if self.game_active:
                #print("In self.game_active") # Deubbging code. Will comment out when fixed. 

                self.ship.update_movement() # Update the movement of the ship
                self._update_bullets() # Update the bullets and draw them to the screen 
                self._update_aliens()# Update the aliens movement
            
            self._update_screen() # Update the screen

            # Make the time clock tick at the end of the run_game(while loop) - The tick method takes one argument: the frame rate for the game. This will run 60 times per second.
            self.clock.tick(120)

    def _check_events(self):
        """Method to check for events."""
        # Watch for keyboard and mouse events (event loop).
        for event in pygame.event.get():
            if (event.type == pygame.QUIT):
                sys.exit()

            self._check_keydown_event(event)
            self._check_keyup_event(event)
            self._check_mousedown_event(event)

    def _check_mousedown_event(self, event):
        """Helper method to check for a mouse down event."""

        if (event.type == pygame.MOUSEBUTTONDOWN):
            self.mouse_pos = pygame.mouse.get_pos()

            print("Im event.type == MOUSEBUTTONDOWN") # Debugging code will comment out when working properly

            self._check_play_button(self.mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Helper method to check if the play button was pressed down."""

        if self.play_button.rect.collidepoint(mouse_pos) and not self.game_active:
            self.game_active = True
            self.game_over_state = False
            self.stats.reset_stats()
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship
            
    #Reafctoring to further break down events and make code easier to read
    def _check_keydown_event(self, event):
        """Respond to keypress down events."""
        if (event.type == pygame.KEYDOWN): # Check if a key was pressed down
                if (event.key == pygame.K_RIGHT): # Check to see what key was pressed down (right arrow key)
                    self.ship.moving_right = True # If the right key was pressed down set moving_right 
                    print(f"self.ship.x: {self.ship.x}") # Debugging code
                    print(f"self.ship.y: {self.ship.y}\n") # Debugging code

                elif (event.key == pygame.K_LEFT): # Check to see if the left key was pressed down
                    self.ship.moving_left = True # If the left key was pressed down then set self.ship.moving_left = True
                    print(f"self.ship.x: {self.ship.x}") # Debugging code
                    print(f"self.ship.y: {self.ship.y}\n") # Debugging code

                elif (event.key == pygame.K_SPACE): # Check to see if the spacebar key was pressed down
                    self._fire_bullet() # Method to fire the bullet

                elif (event.key == pygame.K_q): # If the q button is pressed quit
                    print("Q button pressed: quiting game\n")
                    sys.exit()

                elif (event.key == pygame.K_d):
                    print(f"self.alien.rect: {self.alien.rect}")
                    print(f"self.alien.rect.x: {self.alien.rect.x}")
                    print(f"self.alien.rect.y: {self.alien.rect.y}\n")

                elif (event.key == pygame.K_p):
                    # print("In KEYDOWN event: k") # Debugging code will be commented out when it is working
                    self.game_active = True
                    self.game_over_state = False
                    self.stats.reset_stats()
                    self.bullets.empty()
                    self.aliens.empty()
                    self._create_fleet()
                    self.ship.center_ship

    def _check_keyup_event(self, event):
        """Respond to keypress up events."""
        if (event.type == pygame.KEYUP):
            if (event.key == pygame.K_RIGHT):
                self.ship.moving_right = False

            elif (event.key == pygame.K_LEFT):
                self.ship.moving_left = False

    def _fire_bullet(self):
        """Method to fire a bullet if the space bar is pressed as defined in the _check_keydown_event(self, event) helper method."""

        if (len(self.bullets) <= self.settings.bullets_allowed):
            # Create a new bullet and add it to the bullets group via an instance of the Bullet class
            new_bullet = Bullet(self)
            # Add the new bullet to the Group of bullets
            self.bullets.add(new_bullet)

        print(self.bullets)
    
    def _update_bullets(self):
        """Helper method to update the bullets in the game - Update the position of the bullets and get rid of the old bullets."""

        # Update the bullets from the class Bullet
        self.bullets.update()

        # Get rid of the bullets that have disappeared off the top of the screen (garbage collection) or else the game will slow down due to the list of bullets growing unnecessarily
        for bullet in self.bullets.copy():
            if (bullet.rect.bottom <= 0):
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions() # Check for collisions with the bullets and aliens


    def _check_bullet_alien_collisions(self):
        """Helper method to check for bullet alien collisions and delete the alien if the bullet hits it. If the alien fleet is empty,
           empty the bullets and re-populate the relentless aliens to start again at the next level."""
        
        # Check if any bullets have hit aliens
        self.collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, False, True)

        if not self.aliens:
            # Destroy existing bullets and create new fleet
            #self.alien_fleet_counter = self.alien_fleet_counter + 1

            self.bullets.empty()
            self._create_fleet()

    def _create_fleet(self):
        """Helper method to create the fleet of Aliens."""

        # Create a new instance of Alien (Basically, create a new Alien) and keep adding aliens until there's no room left. 
        # Spacing between the aliens is one alien width (60 pixels (60x58))
        alien = Alien(self)
        # self.aliens.add(self.alien) # Debugging code will comment out when working

        # Get the alien width from the rect of alien
        self.alien_width = self.alien.rect.width

        self.current_x = self.alien_width
        #print(f"self.current.x (OUTSIDE OF WHILE LOOP): {self.current_x}") # Debugging code we will comment this out when we know that everything is working properly
        #while (self.current_x < (self.settings.screen_width - (2 * self.alien_width))):
            #self.new_alien = Alien(self) #Create a new alien
            #self.new_alien.x = self.current_x
            #print(f"self.new_alien.x (IN LOOP): {self.new_alien.x}") # Debugging code we will comment this out when we know that everything is working properly
            #self.new_alien.rect.x = self.current_x
            #print(f"self.new_alien.rect.x (IN LOOP): {self.new_alien.rect.x}") # Debugging code we will comment this out when we know that everything is working properly

            # Add the alien to the Alien group created above using sprite.Group() and add alien to it
            #self.aliens.add(self.new_alien)
            # Update the self.current_x value 
            #self.current_x = self.current_x + (2 * self.alien_width)
            #print(f"self.current_x (AFTER ADJUSTING VIA FORMULA: self.current_x = self.current_x + (2 * self.alien_width(60)): {self.current_x}") # Debugging code we will comment this out when we know that everything is working properly

        # Get the aliens width and height for the row placement in the nested while loop. This inside loop with focus on the horizontal aliens (x-coordinate) and the outside loop will focus on the vertical aliens (y - coordinate)
        self.new_alien_width, self.new_alien_height = self.alien.rect.size
        #print(f"self.new_alien_width: {self.new_alien_width}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.new_alien_height: {self.new_alien_height}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.alien.rect.size: {self.alien.rect.size}") # Debugging code we will comment this out when we know that everything is working properly

        # Set the x and y coordinates to the height and width of the alien
        self.current_x = self.new_alien_width
        self.current_y = self.new_alien_height
        #print(f"self.current_x: {self.current_x}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.current_y: {self.current_y}") # Debugging code we will comment this out when we know that everything is working properly
        
        while self.current_y < (self.settings.screen_height - 3 * self.new_alien_height):
            while self.current_x < (self.settings.screen_width - 2 * self.new_alien_width):
                self._create_alien(self.current_x, self.current_y)
                self.current_x = (self.current_x + (2 * self.new_alien_width))

            # Finished a row; reset x value, and increment y value
            self.current_x = self.alien_width
            self.current_y = self.current_y + 2 * self.new_alien_height

        # Create an alien and keep adding aliens untilt here is no room left using a newsted while loop
        #while (current_y

        #print(f"self.current_x: {self.current_x}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.screen_rect: {self.screen_rect}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.screen_rect_x: {self.screen_rect_x}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.settings.screen_width: {self.settings.screen_width}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.alien_width: {self.alien_width}") # Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.new_alien.x: {self.new_alien.x}") #
        # 
        #  Debugging code we will comment this out when we know that everything is working properly
        #print(f"self.new_alien.rect.x: {self.new_alien.rect.x}") # Debugging code we will comment this out when we know that everything is working properly

    def _create_alien(self, x_position, y_position):
        """Helper method to create the alien and place it in the row."""

        self.new_alien = Alien(self) # Create a new alien
        self.new_alien.x = x_position
        self.new_alien.y = y_position
        #print(f"self.new_alien.x (IN _CREATE_ALIEN()): {self.new_alien.x}") # Debugging code we will comment this out when we know that everything is working properly
        self.new_alien.rect.x = x_position
        self.new_alien.rect.y = y_position
        #print(f"self.new_alien.rect.x (IN _CREATE_ALIEN())): {self.new_alien.rect.x}") # Debugging code we will comment this out when we know that everything is working properly
            
        # Add the alien to the Alien group created above using sprite.Group() and add alien to it
        self.aliens.add(self.new_alien)

   
    def _update_aliens(self):
        """Helper method to update the aliens and move them."""

        self._check_fleet_edges()
        self.aliens.update() 

        self._check_alien_ship_collisions() # Check for any alien collisions with the ship by calling this method

    def _check_alien_ship_collisions(self):
        """Helper method to check for Alien and Ship Collisions. If the Aliens collide with the ship or reach the bottom of the screen, you lose."""

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            print("Ship Hit!!!")
            self._ship_hit() # Call the helper method _ship_hit 

        self._check_aliens_bottom() # Check to see if any of the aliens have reached the bottom of the screen

    def _check_aliens_bottom(self):
        """Helper method to check whether an alien ship has reached the bottom of the screen."""

        #print("In _check_aliens_bottom") Debugging code will comment out when working properly.

        # For loop to go through all of the aliens
        for alien in self.aliens.sprites():
            if (alien.rect.bottom >= self.settings.screen_height):
                print("Alien hit the bottom of the screen!")
                self._ship_hit() # Call the ship hit method
                break # break out of the loop


    def _ship_hit(self):
        """Helper method to respond when the ship is hit by the alien."""
            
        print(f"self.stats.ships_left in AlienInvasion: {self.stats.ships_left}")
        self.stats.ships_left = self.stats.ships_left - 1

        if self.stats.ships_left > 0:
            print(f"self.stats.ships_left in AlienInvasion: {self.stats.ships_left}")

            self.bullets.empty() # Remove all of the bullets from the group
            self.aliens.empty() # Remove all of the aliens from the group
            self.ship.center_ship() # Center the ship on the screen.

            sleep(3.5)# Pause for a second before the new screen re-appears
                
            # If there are 0 ships left then the game is over
        else: 
            print(f"Game Over! ZERO lives left. {self.stats.ships_left}")
            self._game_over() # Call the game over method
            self.game_active = False
            self.game_over_state = True


    def _game_over(self):
        """Helper method for game over."""

        self.font = pygame.font.SysFont(None, 48)
        self.msg_surface = self.font.render("GAME OVER", True, (255, 0, 0))
        self.msg_rect = self.msg_surface.get_rect(center=self.screen.get_rect().center)
        self.screen.blit(self.msg_surface, self.msg_rect)

    def _check_fleet_edges(self):
        """Helper method to check whether the fleet has reached the end of the screen and respond appropriately."""

        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
    
    def _change_fleet_direction(self):
        """Helper method to change the fleet direction if it hits a wall as returned (True means it hit a wall) in check_edges()."""

        # Drop the entire fleet and change its fleet direction
        for alien in self.aliens.sprites():
            #print(f"alien.rect.y (IN _change_fleet_direction(): {alien.rect.y}")
            alien.rect.y = alien.rect.y + self.settings.alien_fleet_drop_speed

        self.settings.fleet_direction = self.settings.fleet_direction * -1
        #print(f"self.settings.fleet_direction: {self.settings.fleet_direction}")


    # Create a helper method which is used only by this class. Helper methods are not allowed to be used by other classes and is for this class only
    def _update_screen(self):
        """Helper method to update the screen when called and flip to the new screen."""

        #Redraw the screen during each pass through of the loop (CLEAR)
        self.screen.fill(self.settings.bg_color)

        if self.game_active:
            # Update bullets (DRAW)
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()

            # Call blitme() from Ship to draw the image of the alien craft to the screen (DRAW)
            self.ship.blitme()

            # Draw the Aliens on the screen
            self.aliens.draw(self.screen)

        elif not self.game_active:
            #self._game_over() # Call the game over method
            if self.game_over_state:
                self._game_over() # Call the game over method
            else:
                self.play_button.draw_button() # Call the draw button method

        # Make the most recently drawn surface visible. Each element is its own surface (UPDATE)
        pygame.display.flip()

if __name__ == '__main__':
    # Make a game instance from the class, and run the game.
    ai = AlienInvasion()
    ai.run_game()