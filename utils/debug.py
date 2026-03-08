import pygame
from os.path import join

from core.config import GameConfig

def draw_info(info):
    screen = pygame.display.get_surface()
    info = str(info)
    font = pygame.font.Font(join("assets","fonts","myfont.ttf"), 32)
    text = font.render(info, True, GameConfig.tx_color)
    rect = text.get_frect(topright=(624,16))
    screen.blit(text, rect)