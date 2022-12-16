import pygame
import os

G_WORKING_DIR = os.path.dirname(os.path.abspath(__file__))

# Function to load an image from the assets/images folder
def LoadImage(imgPath):
    return pygame.image.load(os.path.join(G_WORKING_DIR, 'assets\\images\\', imgPath + '.png'))

# Function to load a sound effect from the assets/sounds folder
def LoadSound(soundPath):
    return pygame.mixer.Sound(os.path.join(G_WORKING_DIR, 'assets\\sounds\\', soundPath + '.mp3'))

# A function to check if a save file exists for a specified player name
def DoesSaveFileExist(path):
    return os.path.exists(os.path.join(G_WORKING_DIR, path))
