import pygame
from pygame import Vector2 as vec

from tetris.config import TetrisConfig
from utils.timer import Timer

class Input:
    def __init__(self):
        self.h_timer = Timer(interval=TetrisConfig.h_interval)
        self.v_timer = Timer(interval=TetrisConfig.v_interval)
        self.r_timer = Timer(interval=TetrisConfig.r_interval)

    def get(self, dt):
        keys = pygame.key.get_pressed()

        x_inp, y_inp = 0, 0
        if self.h_timer.tick(dt):
            if keys[pygame.K_LEFT]:
                x_inp = -1
                self.h_timer.reset()
            if keys[pygame.K_RIGHT]:
                x_inp = 1
                self.h_timer.reset()

        if self.v_timer.tick(dt):
            y_inp = 1
            self.v_timer.reset()

        r_dir = 0
        if self.r_timer.tick(dt):
            if keys[pygame.K_UP]:
                r_dir = 1
                self.r_timer.reset()
            if keys[pygame.K_DOWN]:
                r_dir = -1
                self.r_timer.reset()

        return vec(x_inp, y_inp), r_dir