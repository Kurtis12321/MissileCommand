import pygame
import Globals
import Constants
import MissileCommand.sprites.Explosion as ExplosionClass
from Utils import LoadImage


class Missile(pygame.sprite.Sprite):

    m_alive = True
    m_targetLocation = pygame.math.Vector2(0, 0)
    m_originalImage = None
    m_speed = 1

    def __init__(self, imgPath, x=0, y=0):
        super().__init__()

        self.image = LoadImage(imgPath)
        self.m_originalImage = self.image

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):
        if self.m_targetLocation.x != self.rect.x or self.m_targetLocation.y != self.rect.y:
            if self.m_targetLocation.x > self.rect.x:
                self.rect.x += self.m_speed
            elif self.m_targetLocation.x < self.rect.x:
                self.rect.x -= self.m_speed
            if self.m_targetLocation.y > self.rect.y:
                self.rect.y += self.m_speed
            elif self.m_targetLocation.y < self.rect.y:
                self.rect.y -= self.m_speed

        # if the missile is close enough to the target location, remove it from the game
        if self.isAtTargetPoint():
            self.createExplosion()
            self.kill()
            self.m_alive = False
        # if the missile is off-screen, remove it from the game
        if self.isOffScreen():
            self.kill()
            self.m_alive = False

    def isOffScreen(self):
        return self.rect.y > Constants.G_SCREEN_HEIGHT or self.rect.x < 0 or self.rect.x > Constants.G_SCREEN_WIDTH

    # Function returns true if the missile is within 10 pixels of the target location
    def isAtTargetPoint(self):
        return self.m_targetLocation.x - 10 < self.rect.x < self.m_targetLocation.x + 10 and self.m_targetLocation.y - 10 < self.rect.y < self.m_targetLocation.y + 10

    # Function creates an explosion at the missile's location
    def createExplosion(self):
        explosion = ExplosionClass.Explosion(self.rect.x, self.rect.y)
        explosion.time = pygame.time.get_ticks()
        Globals.g_otherSpritesGroup.add(explosion)
