import pygame

enemyMissiles = pygame.sprite.Group()
playerMissiles = pygame.sprite.Group()

# Returns true if the two sprites collide
def isColliding(sprite1, sprite2):
    return sprite1.rect.colliderect(sprite2.rect)