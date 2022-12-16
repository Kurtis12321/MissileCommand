g_canFire = True  # used to prevent player firing too many missiles at once

# Create player
g_s_player = None
# Create crosshair
g_s_crosshair = None

# Create groups for sprites
g_playerBasesGroup = None
g_enemyMissileGroup = None
g_playerMissileGroup = None
g_otherSpritesGroup = None

# Keep track of the number of missiles fired and hit
g_enemyMissilesSpawned = 0
g_enemyMissilesDestroyed = 0
g_playerMissilesFired = 0

g_gameOver = False
g_gameWon = False
