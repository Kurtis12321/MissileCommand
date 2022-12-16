import pygame
from Utils import LoadImage

class Base(pygame.sprite.Sprite):
    def __init__(self, x, y, imgPath):
        super().__init__()

        self.image = LoadImage(imgPath)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))
