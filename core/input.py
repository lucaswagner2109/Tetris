import pygame
from pygame import Vector2 as vec

class Input:
    def __init__(self):
        self.dir = vec()
        self.rot = False

    def get(self):
        keys = pygame.key.get_pressed()

        x_inp = 0
        if keys[pygame.K_LEFT]:
            x_inp = -1
        if keys[pygame.K_RIGHT]:
            x_inp = 1

        rot = True if keys[pygame.K_SPACE] else False

        self.dir.x = x_inp
        self.rot = rot
        return self.dir, self.rot