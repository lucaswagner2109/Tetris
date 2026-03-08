from core.state import State
from core.scene import Scene
from tetris.config import TetrisConfig
from tetris.shape import Shape
from tetris.controller import ShapeController
from tetris.grid import Grid

from sprites.block import Block

from pygame import Vector2 as vec

class Play(State):
    def on_enter(self):
        self.all_sprites = Scene()
        self.controller = ShapeController()

        self.controller.set_shape(
            Shape(
                type="S",
                pos=vec(80,16),
                groups=self.all_sprites
            )
        )
        self.grid = Grid(
            pos=TetrisConfig.grid_pos,
            size=TetrisConfig.grid_size
            )

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        self.controller.update(dt)
        # self.all_sprites.update(dt)

    def draw(self):
        self.all_sprites.draw()

    def __repr__(self):
        return "Play"