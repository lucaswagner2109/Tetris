from core.state import State
from core.scene import Scene
from core.input import Input
from tetris.shape import Shape
from tetris.controller import ShapeController

from pygame import Vector2 as vec

class Play(State):
    def on_enter(self):
        self.all_sprites = Scene()
        self.input = Input()
        self.controller = ShapeController()

        self.controller.set_shape(
            Shape(
                type="T",
                pos=vec(160,160),
                groups=self.all_sprites
            )
        )

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        dir, rot = self.input.get(dt)
        self.controller.move_shape(dir, rot)
        self.all_sprites.update()

    def draw(self):
        self.all_sprites.draw()

    def __repr__(self):
        return "Play"