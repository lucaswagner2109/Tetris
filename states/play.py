from core.state import State
from core.scene import Scene
from core.input import Input
from tetris.shape import Shape
from tetris.controller import ShapeController

from utils.debug import draw_info

from pygame import Vector2 as vec

class Play(State):
    def on_enter(self):
        self.all_sprites = Scene()
        self.input = Input()
        self.controller = ShapeController()

        self.controller.set_shape(
            Shape(
                type="I",
                pos=vec(160,160),
                groups=self.all_sprites
            )
        )

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        dir = self.input.get()
        self.controller.move_shape(dir)
        self.all_sprites.update()

    def draw(self):
        self.all_sprites.draw()
        
        if self.game.debug:
            draw_info(self.input.dir)

    def __repr__(self):
        return "Play"