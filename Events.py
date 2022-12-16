import pygame

def quitGame():
    pygame.quit()
    quit(0)


# Event handler - handles all events in the game
def handleEvents(event):
    if event.type == pygame.QUIT:
        quitGame()

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
            quitGame()
