import pygame
import sys

# This starts the entire pygame library
pygame.init()

# Creating the main window
screen = pygame.display.set_mode((400, 500))

# This creates a clock object to influence time
clock = pygame.time.Clock()

test_surface = pygame.Surface((100, 200))
test_surface.fill((0, 0, 255)) # Make it blue

x_pos = 200
# Setting the main game loop condition
while True: 
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() 
            sys.exit() # Exits the program completely
    screen.fill((175, 215, 70)) # Makes the screen green
    x_pos += 1
    screen.blit(test_surface, (x_pos, 250)) 
    pygame.display.update() # This updates the display to show any changes made
    clock.tick(60) # This limits the loop to run at 60 frames per second
