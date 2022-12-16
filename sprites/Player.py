import pygame
from Utils import LoadImage


class Player(pygame.sprite.Sprite):

    m_name = 'player'
    m_score = 0
    m_lives = 3  # lives (num of bases left)

    # Constructor (x, y, imgPath = img file name)
    def __init__(self, x, y, imgPath, name):
        super().__init__()

        self.image = LoadImage(imgPath)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.m_name = name

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

    def GetMousePos(self):
        return pygame.mouse.get_pos()

    def incScore(self):
        self.m_score += 1

    def decLives(self):
        self.m_lives -= 1

    def getName(self):
        return self.m_name

    def getScore(self):
        return self.m_score

    def getLives(self):
        return self.m_lives
