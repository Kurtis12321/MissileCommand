import random
import Constants
import MissileCommand.sprites.Missile as MissileClass


class EnemyMissile(MissileClass.Missile):
    def __init__(self, imgPath):
        super().__init__(imgPath)

        self.rect.x = random.randrange(0, Constants.G_SCREEN_WIDTH)
        self.rect.y = 0

        self.m_targetLocation.x = random.randrange(0, Constants.G_SCREEN_WIDTH)
        self.m_targetLocation.y = Constants.G_SCREEN_HEIGHT
