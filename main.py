import math
import Utils
import pygame

import Globals as G
from Constants import *

from Events import handleEvents
from Collision import isColliding

import sprites.Player as PlayerClass
import sprites.Base as BaseClass
import sprites.EnemyMissile as EnemyMissileClass
import sprites.Crosshair as CrosshairClass
import sprites.PlayerMissile as PlayerMissileClass
import sprites.Explosion as ExplosionClass

# Initialize global variables

# Get player name from user
g_playerName = input('Enter your name: ')

# Create player
G.g_s_player = PlayerClass.Player(300, 350, 'player', g_playerName)
G.g_canFire = True  # used to prevent player firing too many missiles at once

# Create crosshair
G.g_s_crosshair = CrosshairClass.Crosshair(0, 0, 'crosshair')

# Create groups for sprites
G.g_playerBasesGroup = pygame.sprite.Group()
G.g_enemyMissileGroup = pygame.sprite.Group()
G.g_playerMissileGroup = pygame.sprite.Group()
G.g_otherSpritesGroup = pygame.sprite.Group()


# Function to handle spawning a new player missile
def fireMissile(targetPoint):
    if G.g_canFire:
        G.g_playerMissileGroup.add(PlayerMissileClass.PlayerMissile
                                   ('playerMissile', G.g_s_player.rect.x, G.g_s_player.rect.y, targetPoint))
        G.g_playerMissilesFired += 1


# Function to handle all events
def eventLoop():
    for event in pygame.event.get():
        handleEvents(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                fireMissile(pygame.mouse.get_pos())


# Function to draw all objects in the game
def drawObjects(screen):
    # Draw player
    G.g_s_player.update()
    G.g_s_player.draw(screen)

    # Update and draw all enemy missiles
    G.g_enemyMissileGroup.update()
    G.g_enemyMissileGroup.draw(screen)

    # Update and draw all player missiles
    G.g_playerMissileGroup.update()
    G.g_playerMissileGroup.draw(screen)

    # Update and draw all player bases
    G.g_playerBasesGroup.update()
    G.g_playerBasesGroup.draw(screen)

    # Update and draw other sprites group
    G.g_otherSpritesGroup.update()
    G.g_otherSpritesGroup.draw(screen)

    # Update and draw crosshair
    G.g_s_crosshair.draw(screen)
    G.g_s_crosshair.update()

    # Display score
    displayText(screen)


# Function to handle spawning and removing enemy missiles
def handleEnemyMissiles():
    # If there are less than 3 enemy missiles, create a new one
    # and add it to the enemy missile group
    if len(G.g_enemyMissileGroup.sprites()) < G_NUM_OF_ENEMY_MISSILES:
        G.g_enemyMissileGroup.add(EnemyMissileClass.EnemyMissile('enemyMissile'))
        G.g_enemyMissilesSpawned += 1

    # Remove any enemy missiles that are no longer alive (off-screen)
    for missile in G.g_enemyMissileGroup.sprites():
        if not missile.m_alive:
            G.g_enemyMissileGroup.remove(missile)


def handlePlayerMissiles():

    # Only allow player to fire one missile at a time
    if len(G.g_playerMissileGroup.sprites()) > 0:
        G.g_canFire = False
    else:
        G.g_canFire = True

    # Remove any player missiles that are no longer alive (off-screen or hit target)
    for missile in G.g_playerMissileGroup.sprites():
        if not missile.m_alive:
            G.g_playerMissileGroup.remove(missile)


# Function to spawn the player bases
def spawnBases():
    for i in range(0, G_NUM_BASES):
        G.g_playerBasesGroup.add(BaseClass.Base(G_LIST_OF_LOCATIONS[i].x, G_LIST_OF_LOCATIONS[i].y, 'base'))


def handlePlayer():
    if G.g_s_player.m_lives <= 0:
        G.g_gameOver = True
        G.g_gameWon = False

    if G.g_enemyMissilesSpawned >= G_MAX_ENEMY_MISSILES:
        G.g_gameOver = True
        G.g_gameWon = True


# Function to check for collisions between objects
def checkCollisions():
    for missile in G.g_enemyMissileGroup.sprites():
        for base in G.g_playerBasesGroup.sprites():
            if isColliding(missile, base):
                G.g_playerBasesGroup.remove(base)
                G.g_enemyMissileGroup.remove(missile)
                G.g_otherSpritesGroup.add(ExplosionClass.Explosion(missile.rect.x, missile.rect.y))
                G.g_s_player.decLives()  # Decrement player lives
        for pMissile in G.g_playerMissileGroup.sprites():
            if isColliding(missile, pMissile):
                G.g_enemyMissileGroup.remove(missile)
                G.g_playerMissileGroup.remove(pMissile)
                G.g_otherSpritesGroup.add(ExplosionClass.Explosion(missile.rect.x, missile.rect.y))
                G.g_s_player.incScore()  # add score for destroying enemy missile
                G.g_enemyMissilesDestroyed += 1


# Function that displays the background image
def drawBackground(screen):
    # draw the background image
    background = Utils.LoadImage('background')
    screen.blit(background, (0, 0))


# Function to display the score and lives text
def displayText(screen):
    # Display score
    font = pygame.font.Font(None, 20)
    scoreText = font.render('Score: ' + str(G.g_s_player.getScore()), True, G_WHITE)
    livesText = font.render('Lives: ' + str(G.g_s_player.getLives()), True, G_WHITE)
    screen.blit(scoreText, (10, 10))
    screen.blit(livesText, (10, 30))


# Function to check if the game is over
def isGameOver():
    return G.g_gameOver


# Function to calculate the accuracy of the player
def getAccuracy():
    if G.g_playerMissilesFired > 0:  # prevent divide by zero error
        return math.floor((G.g_enemyMissilesDestroyed / G.g_playerMissilesFired) * 100)
    else:
        return 0


# Function to save the players stats to a file
def savePlayerStats():
    path = "saves\\" + G.g_s_player.getName() + '-stats.txt'

    if Utils.DoesSaveFileExist(path):
        file = open(path, 'a')
        file.write('----------------------------------------\n')
    else:
        file = open(path, 'a')
    file.write('Game Won: ' + str(G.g_gameWon) + '\n')
    file.write('Score: ' + str(G.g_s_player.getScore() * G.g_s_player.getLives()) + '\n')
    file.write('Bases Saved: ' + str(G.g_s_player.getLives()) + '\n')
    file.write('Missiles Fired: ' + str(G.g_playerMissilesFired) + '\n')
    file.write('Enemy Missiles Fired: ' + str(G.g_enemyMissilesSpawned) + '\n')
    file.write('Enemy Missiles Destroyed: ' + str(G.g_enemyMissilesDestroyed) + '\n')
    file.write('Accuracy: ' + str(getAccuracy()) + '%\n')
    file.close()


# Function to display the game over screen
def gameOver():

    screen = pygame.display.set_mode((G_SCREEN_WIDTH, G_SCREEN_HEIGHT))
    screen.fill(G_BLACK)

    font = pygame.font.Font(None, 36)

    if G.g_gameWon:
        text = font.render("You won!", 1, G_WHITE)
    else:
        text = font.render("Game Over", 1, G_WHITE)

    textRect = text.get_rect()
    textRect.centerx = screen.get_rect().centerx
    textRect.centery = screen.get_rect().centery

    screen.blit(text, textRect)
    pygame.display.flip()

    while True:  # Wait for user to quit
        eventLoop()


# Initialize pygame and base sprites
def init():
    pygame.init()

    # Hide cursor
    pygame.mouse.set_visible(False)
    pygame.display.set_caption('Missile Command')

    spawnBases()


# Main function
def main():
    init()

    clock = pygame.time.Clock()  # create a clock object for timing
    screen = pygame.display.set_mode((G_SCREEN_WIDTH, G_SCREEN_HEIGHT))  # create a display surface

    # Main game loop
    running = True
    while running:
        # Clear the screen
        drawBackground(screen)

        eventLoop()
        checkCollisions()

        handlePlayer()
        handleEnemyMissiles()
        handlePlayerMissiles()

        drawObjects(screen)

        # Check if game is over
        if isGameOver():
            running = False

        pygame.display.update()  # update the screen
        clock.tick(G_FRAME_RATE)  # limit the frame rate

    savePlayerStats()
    gameOver()


main()
