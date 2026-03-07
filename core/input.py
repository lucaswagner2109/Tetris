import pygame
from pygame import Vector2 as vec
from utils.timer import Timer

class Input:
    def __init__(self):
        self.dir = vec()
        self.rot = vec()

        # Need to look at this again
        self.h_timer = Timer(interval=0.25)
        self.r_timer = Timer(interval=0.25)

    def get(self, dt):
        keys = pygame.key.get_pressed()

        x_inp = 0
        if self.h_timer.tick(dt):
            if keys[pygame.K_LEFT]:
                x_inp = -1
                self.h_timer.reset()
            if keys[pygame.K_RIGHT]:
                x_inp = 1
                self.h_timer.reset()

        rot = 0
        if self.r_timer.tick(dt):
            if keys[pygame.K_UP]:
                rot = 1
                self.r_timer.reset()
            if keys[pygame.K_DOWN]:
                rot = -1
                self.r_timer.reset()

        self.dir.x = x_inp
        self.rot = rot
        return self.dir, self.rot