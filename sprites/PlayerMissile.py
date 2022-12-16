import MissileCommand.sprites.Missile as MissileClass


class PlayerMissile(MissileClass.Missile):

    def __init__(self, imgPath, x, y, targetPoint):
        super().__init__(imgPath, x, y)

        self.m_targetLocation.x = targetPoint[0]
        self.m_targetLocation.y = targetPoint[1]
        self.m_speed = 5 # set the speed of the missile
