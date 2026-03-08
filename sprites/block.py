import pygame
from os.path import join

from utils.support import import_image

class Block(pygame.sprite.Sprite):
    def __init__(self, pos, color="grey", groups=None):
        super().__init__(groups)
        file_name = f"{color}_block.png"
        path = join("assets","graphics",file_name)

        self.image = import_image(path)
        self.rect = self.image.get_frect(topleft=pos)