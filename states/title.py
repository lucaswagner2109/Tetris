import pygame
from core.state import State
from states.play import Play

class Title(State):
    def on_enter(self):
        pass

    def on_exit(self):
        pass

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.game.states.switch(Play(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        pass

    def __repr__(self):
        return "Title"