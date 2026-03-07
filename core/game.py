import pygame, sys
from core.config import *
from core.state import StateStack
from utils.debug import draw_info

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(GameConfig.title)

        self.screen = pygame.display.set_mode(GameConfig.window_size)

        self.clock = pygame.time.Clock()
        self.states = StateStack()
        
    def run(self, debug):

        self.debug = debug

        while not self.states.empty():
            dt = self.clock.tick(GameConfig.fps) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                self.states.handle_event(event)
        
            self.screen.fill(GameConfig.bg_color)
            self.states.update(dt)
            self.states.draw()
  
            if self.debug:
                draw_info(self.states.peek())

            pygame.display.update()

        pygame.quit()
