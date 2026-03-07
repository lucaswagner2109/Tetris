import pygame

def import_image(path, alpha=True):
    if alpha:
        surface = pygame.image.load(path).convert_alpha()
    else:
        surface = pygame.image.load(path).convert()
    return surface