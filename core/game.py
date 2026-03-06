import pygame, sys
from core.config import *
from core.state import StateStack

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((GameConfig.width, GameConfig.height))
        pygame.display.set_caption(GameConfig.title)
        self.clock = pygame.time.Clock()
        self.states = StateStack()
        self.running = True

    def quit(self):
        pygame.quit()
        sys.exit()

    def run(self, debug):
        while not self.states.empty():
            dt = self.clock.tick(GameConfig.fps) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                
                self.states.handle_event(event)
        
            self.states.update(dt)
            self.states.draw(self.screen)
            pygame.display.flip()
            
            if debug:
                print(self.states.peek())

        pygame.quit()
