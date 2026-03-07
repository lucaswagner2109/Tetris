import pygame

from core.config import GameConfig

class Scene(pygame.sprite.Group):

    def __init__(self):
        super().__init__()
        self.screen = pygame.display.get_surface()
        self.scale = GameConfig.window_scale

    def draw(self):
        for sprite in self:
            scaled_image = pygame.transform.scale(
                sprite.image,
                (int(sprite.image.get_width() * self.scale),
                 int(sprite.image.get_height() * self.scale))
            )
            scaled_rect = scaled_image.get_rect(
                topleft=(sprite.rect.x * self.scale, sprite.rect.y * self.scale)
            )
            self.screen.blit(scaled_image, scaled_rect.topleft)