import pygame

loc1 = pygame.math.Vector2(100, 410)
loc2 = pygame.math.Vector2(500, 410)
loc3 = pygame.math.Vector2(0, 410)
loc4 = pygame.math.Vector2(600, 410)
loc5 = pygame.math.Vector2(200, 410)
loc6 = pygame.math.Vector2(400, 410)

G_SCREEN_WIDTH = 800
G_SCREEN_HEIGHT = 450

# Constants for the difficulty of the game
G_NUM_BASES = 6  # number of bases the player has to defend
G_NUM_OF_ENEMY_MISSILES = 3  # Number of enemy missiles to spawn at a time
G_MAX_ENEMY_MISSILES = 20  # Number of missiles to spawn until the game ends

G_LIST_OF_LOCATIONS = [loc1, loc2, loc3, loc4, loc5, loc6]  # List of locations for the bases to spawn at

G_FRAME_RATE = 60  # Frame rate of the game

G_BLACK = (0, 0, 0)  # Black colour
G_WHITE = (255, 255, 255)  # White colour
