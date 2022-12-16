import pygame
from Utils import LoadImage
from Utils import LoadSound


class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = LoadImage('explosion')

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.time = None
        self.explosionSound = LoadSound('explosion')
        self.explosionSound.play()

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):
        # kill after 2 seconds
        if self.time is not None:
            if pygame.time.get_ticks() - self.time > 2000:
                self.kill()
